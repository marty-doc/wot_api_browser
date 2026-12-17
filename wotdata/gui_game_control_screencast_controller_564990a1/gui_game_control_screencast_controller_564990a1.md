# gui.game_control.screencast_controller runtime API

- Module: gui.game_control.screencast_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:50Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.game_control.screencast_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BigWorld", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IScreenCastController", 
    "ScreenCastController", 
    "absolute_import", 
    "dependency", 
    "getPlayerDatabaseID"
  ]
}

### gui.game_control.screencast_controller.IArenaVehiclesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

### gui.game_control.screencast_controller.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "chatCommand", 
      "durationMS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chatCommands", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.IBattleSessionProvider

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

### gui.game_control.screencast_controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider", 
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

### gui.game_control.screencast_controller.IScreenCastController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.screencast_controller.ScreenCastController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ScreenCastController__checkDbID", 
    "_ScreenCastController__update", 
    "_dbID", 
    "_isBattleCtrlInit", 
    "_isSet", 
    "fini", 
    "invalidateArenaInfo", 
    "invalidateVehiclesInfo", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "sessionProvider"
  ], 
  "bases": [
    "skeletons.gui.game_control.IScreenCastController", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.game_control.screencast_controller.ScreenCastController._ScreenCastController__checkDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/screencast_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.ScreenCastController._ScreenCastController__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/screencast_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.ScreenCastController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/screencast_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.ScreenCastController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/screencast_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.ScreenCastController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/screencast_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.ScreenCastController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/screencast_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.ScreenCastController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/screencast_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.ScreenCastController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/screencast_controller.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.ScreenCastController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/screencast_controller.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.screencast_controller.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 452, 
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

- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.game_control.screencast_controller.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.screencast_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.screencast_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.screencast_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.screencast_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.screencast_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.screencast_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.screencast_controller.IScreenCastController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController._ScreenCastController__checkDbID (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController._ScreenCastController__update (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.fini (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.invalidateArenaInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.onDisconnected (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.onLobbyInited (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.game_control.screencast_controller.ScreenCastController — INHERITS → skeletons.gui.game_control.IScreenCastController (Runtime class __bases__)
- gui.game_control.screencast_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.screencast_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:50Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 65 relationships.
