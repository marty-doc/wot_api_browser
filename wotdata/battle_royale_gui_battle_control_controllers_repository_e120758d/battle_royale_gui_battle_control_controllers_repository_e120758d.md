# battle_royale.gui.battle_control.controllers.repository runtime API

- Module: battle_royale.gui.battle_control.controllers.repository
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:04Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_control.controllers.repository

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BRVOIPController", 
    "BattleRoyaleAppearanceCacheController", 
    "BattleRoyaleControllersRepository", 
    "NotificationManager", 
    "ShotsResultSoundController", 
    "_ControllersRepository", 
    "absolute_import", 
    "battle_field_ctrl", 
    "battle_hints_ctrl", 
    "death_ctrl", 
    "debug_ctrl", 
    "default_maps_ctrl", 
    "perk_ctrl", 
    "progression_ctrl", 
    "radar_ctrl", 
    "registerBRBattleRepo", 
    "registerBattleControllerRepo", 
    "spawn_ctrl", 
    "vehicles_count_ctrl"
  ]
}

### battle_royale.gui.battle_control.controllers.repository.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_BRVOIPController__VOIPManager", 
    "_BRVOIPController__handleKeyEvent", 
    "_BRVOIPController__isSoloPlayer", 
    "_BRVOIPController__onChannelAvailable", 
    "_BRVOIPController__restoreChannelState", 
    "_BRVOIPController__sessionProvider", 
    "_BRVOIPController__settingsCore", 
    "_BRVOIPController__subscribe", 
    "_BRVOIPController__tryActivateVOIP", 
    "_BRVOIPController__unsubscribe", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "isJoined", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "startControl", 
    "stopControl", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IBRVOIPController"
  ]
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__VOIPManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__isSoloPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__onChannelAvailable

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__restoreChannelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__tryActivateVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isTeamVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isVoipSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.startControl

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.toggleChannelConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EQUIPMENT_VEHICLES", 
    "FORCED_CACHED_VEHICLES", 
    "_precacheExtraResources", 
    "arenaLoadCompleted"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

### battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController._precacheExtraResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_appearance_cache_ctrl.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_appearance_cache_ctrl.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.BattleRoyaleControllersRepository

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

### battle_royale.gui.battle_control.controllers.repository.BattleRoyaleControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BattleRoyaleControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/repository.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.NotificationManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "RESPAWN_ADDITIONAL_DELAY", 
    "RESPAWN_FAST_SHOW_TIME", 
    "addRespawnMessage", 
    "addRespawnPanel", 
    "addUpgradePanelHandler", 
    "clearQueue", 
    "fini", 
    "handlersList", 
    "onHandlerRealised", 
    "setCurrentHandler", 
    "setUpgradeVisibility", 
    "update", 
    "updateHandlersDependencies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.addRespawnMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.addRespawnPanel

- Kind: method
- Signature: (self, panel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "panel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.addUpgradePanelHandler

- Kind: method
- Signature: (self, handlerMethod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handlerMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.clearQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.handlersList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager"
}

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.onHandlerRealised

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.setCurrentHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.setUpgradeVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.updateHandlersDependencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController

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

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController", 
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

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getBestShotResultSound

- Kind: method
- Signature: (self, currBest, newSoundName, otherData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController", 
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

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getBestSoundEventName

- Kind: method
- Signature: (self, bestSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController", 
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

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController", 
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

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getVehicleHitResultSound

- Kind: method
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController", 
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

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController", 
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

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController", 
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

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository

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

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addArenaController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository", 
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

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addArenaViewController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository", 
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

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addController

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository", 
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

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addViewController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository", 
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

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository", 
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

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository", 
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

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.getController

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository", 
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

### battle_royale.gui.battle_control.controllers.repository.registerBRBattleRepo

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/repository.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.repository.registerBattleControllerRepo

- Kind: function
- Signature: (guiType, repoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiType", 
      "repoCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 241, 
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

- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__handleKeyEvent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__isSoloPlayer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__onChannelAvailable (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__restoreChannelState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__subscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__tryActivateVOIP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__unsubscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BRVOIPController.arenaLoadCompleted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BRVOIPController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BRVOIPController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BRVOIPController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BRVOIPController.toggleChannelConnection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__VOIPManager (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isJoined (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isVoipEnabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isVoipSupported (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController — INHERITS → gui.battle_control.arena_info.interfaces.IBRVOIPController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController._precacheExtraResources (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.repository.BattleRoyaleControllersRepository — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.BattleRoyaleControllersRepository.create (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BattleRoyaleControllersRepository — INHERITS → gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.NotificationManager.addRespawnMessage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.NotificationManager.addRespawnPanel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.NotificationManager.addUpgradePanelHandler (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.NotificationManager.clearQueue (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.NotificationManager.fini (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.NotificationManager.onHandlerRealised (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.NotificationManager.setCurrentHandler (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.NotificationManager.setUpgradeVisibility (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.NotificationManager.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.NotificationManager.updateHandlersDependencies (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.repository.NotificationManager.handlersList (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController — INHERITS → skeletons.gui.sounds.IShotsResultSoundController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addArenaController (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addArenaViewController (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addController (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addViewController (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository._ControllersRepository.create (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository._ControllersRepository.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.repository._ControllersRepository.getController (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository — INHERITS → gui.battle_control.controllers.interfaces.IBattleControllersRepository (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.repository — IMPORTS → battle_royale.gui.battle_control.controllers.death_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository — IMPORTS → battle_royale.gui.battle_control.controllers.progression_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository — IMPORTS → battle_royale.gui.battle_control.controllers.radar_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository — IMPORTS → battle_royale.gui.battle_control.controllers.spawn_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository — IMPORTS → battle_royale.gui.battle_control.controllers.vehicles_count_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.battle_field_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.battle_hints.controller (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.default_maps_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.perk_ctrl (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:04Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 61 relationships.
