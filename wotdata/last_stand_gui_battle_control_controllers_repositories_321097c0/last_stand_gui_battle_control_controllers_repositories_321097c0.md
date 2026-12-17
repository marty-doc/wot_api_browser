# last_stand.gui.battle_control.controllers.repositories runtime API

- Module: last_stand.gui.battle_control.controllers.repositories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:16Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.controllers.repositories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ControllersRepositoryByBonuses", 
    "ILSController", 
    "LSChatCommandsController", 
    "LastStandControllerRepository", 
    "LastStandSharedControllersRepository", 
    "SharedControllersRepository", 
    "ShotsResultSoundController", 
    "absolute_import", 
    "appearance_cache_ctrl", 
    "battle_field_ctrl", 
    "battle_gui_controller", 
    "battle_hints_ctrl", 
    "debug_ctrl", 
    "default_maps_ctrl", 
    "dependency", 
    "perk_ctrl", 
    "personal_death_zones_gui_ctrl", 
    "team_bases_ctrl", 
    "typing", 
    "voip_ctrl"
  ]
}

### last_stand.gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

### last_stand.gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.battle_control.controllers.repositories.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.LSChatCommandsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_lsCtrl", 
    "handleContexChatCommand"
  ], 
  "bases": [
    "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
  ]
}

### last_stand.gui.battle_control.controllers.repositories.LSChatCommandsController.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.LSChatCommandsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.LastStandControllerRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_lsCtrl", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

### last_stand.gui.battle_control.controllers.repositories.LastStandControllerRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.LastStandControllerRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/repositories.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.LastStandSharedControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getChatCommandsController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.SharedControllersRepository"
  ]
}

### last_stand.gui.battle_control.controllers.repositories.LastStandSharedControllersRepository.getChatCommandsController

- Kind: method
- Signature: (cls, setup, feedback, ammo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.LastStandSharedControllersRepository", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "setup", 
      "feedback", 
      "ammo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/repositories.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "getAreaMarkersController", 
    "getArenaBorderController", 
    "getChatCommandsController", 
    "getMessagesController", 
    "getOptionalDevicesController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getAreaMarkersController

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getArenaBorderController

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getChatCommandsController

- Kind: method
- Signature: (cls, setup, feedback, ammo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "setup", 
      "feedback", 
      "ammo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getMessagesController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getOptionalDevicesController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ENEMY_AND_CHASSIS_DAMAGED_BY_PROJECTILE", 
    "ENEMY_AND_GUN_DAMAGED_BY_PROJECTILE", 
    "ENEMY_DAMAGED_BY_DIRECT_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NOT_PIERCING", 
    "ENEMY_DAMAGED_BY_PROJECTILE", 
    "ENEMY_NOT_DAMAGED_AND_NOT_PIERCED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_NOT_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_RICOCHET", 
    "_ARMOR_SCREEN_FLAGS", 
    "_DEFAULT_EVENT_PREFIX", 
    "_FREQUENT_EVENT_PREFIX", 
    "_SHOT_RESULT_SOUND_PRIORITIES", 
    "_ShotsResultSoundController__invalidateCurrentVehicle", 
    "_ShotsResultSoundController__sessionProvider", 
    "getBestShotResultSound", 
    "getBestSoundEventName", 
    "getControllerID", 
    "getVehicleHitResultSound", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "skeletons.gui.sounds.IShotsResultSoundController"
  ]
}

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestShotResultSound

- Kind: method
- Signature: (self, currBest, newSoundName, otherData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currBest", 
      "newSoundName", 
      "otherData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestSoundEventName

- Kind: method
- Signature: (self, bestSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bestSound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getVehicleHitResultSound

- Kind: method
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "enemyVehID", 
      "hitFlags", 
      "enemiesHitCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 243, 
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

- last_stand.gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses.create (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses — INHERITS → gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.repositories.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.repositories.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.LSChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.LSChatCommandsController.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.LSChatCommandsController — INHERITS → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.LastStandControllerRepository — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.LastStandControllerRepository.create (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.LastStandControllerRepository — INHERITS → gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.LastStandSharedControllersRepository — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.LastStandSharedControllersRepository.getChatCommandsController (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.LastStandSharedControllersRepository — INHERITS → gui.battle_control.controllers.repositories.SharedControllersRepository (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.create (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getAreaMarkersController (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getArenaBorderController (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getChatCommandsController (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getMessagesController (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getOptionalDevicesController (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository — INHERITS → gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getControllerID (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.startControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController — INHERITS → skeletons.gui.sounds.IShotsResultSoundController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.battle_field_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.battle_hints.controller (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.default_maps_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.perk_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.personal_death_zones_gui_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.team_bases_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories — IMPORTS → last_stand.gui.battle_control.controllers.appearance_cache_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories — IMPORTS → last_stand.gui.battle_control.controllers.battle_gui_controller (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories — IMPORTS → last_stand.gui.battle_control.controllers.voip_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:16Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 57 relationships.
