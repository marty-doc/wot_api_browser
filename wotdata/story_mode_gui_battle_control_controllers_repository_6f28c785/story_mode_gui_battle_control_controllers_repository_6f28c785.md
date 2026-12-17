# story_mode.gui.battle_control.controllers.repository runtime API

- Module: story_mode.gui.battle_control.controllers.repository
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:59Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_control.controllers.repository

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AppearanceCacheController", 
    "EpicShotsResultSoundsController", 
    "OnboardingRepository", 
    "OverrideSettingsController", 
    "SharedControllersRepository", 
    "StoryModeBattleMessagesController", 
    "StoryModeBattleMessagesPlayer", 
    "StoryModeRepository", 
    "StoryModeSharedRepository", 
    "_ControllersRepository", 
    "absolute_import", 
    "battle_hints_ctrl", 
    "debug_ctrl", 
    "vse_hud_settings_ctrl"
  ]
}

### story_mode.gui.battle_control.controllers.repository.AppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController"
  ]
}

### story_mode.gui.battle_control.controllers.repository.AppearanceCacheController.updateSpawnList

- Kind: method
- Signature: (self, spawnListData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.AppearanceCacheController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spawnListData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/appearance_cache_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository.EpicShotsResultSoundsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDestructibleHitResultSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
  ]
}

### story_mode.gui.battle_control.controllers.repository.EpicShotsResultSoundsController.getDestructibleHitResultSound

- Kind: method
- Signature: (self, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.EpicShotsResultSoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/epic_battle_sounds.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository.OnboardingRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.repository.StoryModeRepository"
  ]
}

### story_mode.gui.battle_control.controllers.repository.OnboardingRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OnboardingRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/repository.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_OVERRIDE_SETTINGS_PATH", 
    "_OverrideSettingsController__onSettingsReady", 
    "_data", 
    "defaultTab", 
    "disabledTabs", 
    "getControllerID", 
    "settingsCache", 
    "settingsCore", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IOverrideSettingsController"
  ]
}

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__onSettingsReady

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OverrideSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/settings_contoller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.defaultTab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OverrideSettingsController"
}

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.disabledTabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OverrideSettingsController"
}

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OverrideSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/settings_contoller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OverrideSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/settings_contoller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OverrideSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/settings_contoller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository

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

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.SharedControllersRepository", 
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

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getAreaMarkersController

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.SharedControllersRepository", 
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

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getArenaBorderController

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.SharedControllersRepository", 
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

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getChatCommandsController

- Kind: method
- Signature: (cls, setup, feedback, ammo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.SharedControllersRepository", 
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

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getMessagesController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.SharedControllersRepository", 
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

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getOptionalDevicesController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.SharedControllersRepository", 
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

### story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "showDestructibleEntityDestroyedMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
  ]
}

### story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesController.showDestructibleEntityDestroyedMessage

- Kind: method
- Signature: (self, avatar, destructibleID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "avatar", 
      "destructibleID", 
      "attackerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/messages_controller.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "showDestructibleEntityDestroyedMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
  ]
}

### story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesPlayer.showDestructibleEntityDestroyedMessage

- Kind: method
- Signature: (self, avatar, destructibleID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "avatar", 
      "destructibleID", 
      "attackerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/messages_controller.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository.StoryModeRepository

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

### story_mode.gui.battle_control.controllers.repository.StoryModeRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.StoryModeRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/repository.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository.StoryModeSharedRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMessagesController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.SharedControllersRepository"
  ]
}

### story_mode.gui.battle_control.controllers.repository.StoryModeSharedRepository.getMessagesController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.StoryModeSharedRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/repository.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository._ControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ctrls", 
    "addArenaController", 
    "addArenaViewController", 
    "addController", 
    "addViewController", 
    "create", 
    "destroy", 
    "getController"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
  ]
}

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.addArenaController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrl", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.addArenaViewController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrl", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.addController

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.addViewController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrl", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.getController

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 424, 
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

- story_mode.gui.battle_control.controllers.repository.AppearanceCacheController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.AppearanceCacheController.updateSpawnList (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.AppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.EpicShotsResultSoundsController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.EpicShotsResultSoundsController.getDestructibleHitResultSound (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.EpicShotsResultSoundsController — INHERITS → gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.OnboardingRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.OnboardingRepository.create (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.OnboardingRepository — INHERITS → story_mode.gui.battle_control.controllers.repository.StoryModeRepository (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__onSettingsReady (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.getControllerID (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.startControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.stopControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.defaultTab (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.disabledTabs (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController — INHERITS → gui.battle_control.arena_info.interfaces.IOverrideSettingsController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.create (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getAreaMarkersController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getArenaBorderController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getChatCommandsController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getMessagesController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getOptionalDevicesController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository — INHERITS → gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesController.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesController — INHERITS → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesPlayer.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesPlayer — INHERITS → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.StoryModeRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.StoryModeRepository.create (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.StoryModeRepository — INHERITS → gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.StoryModeSharedRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository.StoryModeSharedRepository.getMessagesController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.StoryModeSharedRepository — INHERITS → gui.battle_control.controllers.repositories.SharedControllersRepository (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository._ControllersRepository.addArenaController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository._ControllersRepository.addArenaViewController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository._ControllersRepository.addController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository._ControllersRepository.addViewController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository._ControllersRepository.create (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository._ControllersRepository.destroy (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → story_mode.gui.battle_control.controllers.repository._ControllersRepository.getController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository — INHERITS → gui.battle_control.controllers.interfaces.IBattleControllersRepository (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.battle_hints.controller (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:59Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 39 relationships.
