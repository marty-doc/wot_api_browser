# ArenaInfoComp7Component runtime API

- Module: ArenaInfoComp7Component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:31Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### ArenaInfoComp7Component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ArenaInfoComp7BaseComponent", 
    "ArenaInfoComp7Component", 
    "BATTLE_CTRL_ID", 
    "Comp7Keys", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "_SCOPE", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "viewitems"
  ]
}

### ArenaInfoComp7Component.ArenaInfoComp7BaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### ArenaInfoComp7Component.ArenaInfoComp7Component

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ArenaInfoComp7Component__invalidateRank", 
    "_ArenaInfoComp7Component__invalidateRanks", 
    "_ArenaInfoComp7Component__onNewVehicleListReceived", 
    "_ArenaInfoComp7Component__onVehicleAdded", 
    "_ArenaInfoComp7Component__sessionProvider", 
    "_ArenaInfoComp7Component__updateBannedVehicles", 
    "_ArenaInfoComp7Component__updateGameModeStats", 
    "_ArenaInfoComp7Component__updateVehicleBanList", 
    "_onAvatarReady", 
    "getCtrlScope", 
    "invalidateVehiclesInfo", 
    "onLeaveWorld", 
    "set_bannedVehicles", 
    "set_ranks", 
    "set_vehicleBanList"
  ], 
  "bases": [
    "ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__invalidateRank

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__invalidateRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__onNewVehicleListReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__onVehicleAdded

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateBannedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateGameModeStats

- Kind: method
- Signature: (ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ranks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateVehicleBanList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component.set_bannedVehicles

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component.set_ranks

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.ArenaInfoComp7Component.set_vehicleBanList

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/ArenaInfoComp7Component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### ArenaInfoComp7Component.Comp7Keys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IS_QUAL_ACTIVE", 
    "RANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### ArenaInfoComp7Component.Comp7Keys.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.Comp7Keys", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.Comp7Keys.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.Comp7Keys", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoComp7Component.IArenaVehiclesController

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

### ArenaInfoComp7Component.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController", 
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

### ArenaInfoComp7Component.IBattleSessionProvider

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

### ArenaInfoComp7Component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider", 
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

### ArenaInfoComp7Component._SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CONTACTS", 
    "INVITATIONS", 
    "LOAD", 
    "OVERRIDE_SETTINGS", 
    "PERIOD", 
    "POSITIONS", 
    "TEAMS_BASES", 
    "VEHICLES", 
    "VIEW_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaInfoComp7Component.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ArenaInfoComp7Component.ArenaInfoComp7BaseComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__invalidateRank (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__invalidateRanks (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__onNewVehicleListReceived (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__onVehicleAdded (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateBannedVehicles (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateGameModeStats (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateVehicleBanList (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._onAvatarReady (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component.getCtrlScope (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component.invalidateVehiclesInfo (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component.onLeaveWorld (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component.set_bannedVehicles (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component.set_ranks (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component.set_vehicleBanList (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — INHERITS → ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent (Runtime class __bases__)
- ArenaInfoComp7Component.ArenaInfoComp7Component — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- ArenaInfoComp7Component.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- ArenaInfoComp7Component.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- ArenaInfoComp7Component.Comp7Keys — DECLARES_METHOD → ArenaInfoComp7Component.Comp7Keys.getKeys (Runtime class dictionary)
- ArenaInfoComp7Component.Comp7Keys — DECLARES_METHOD → ArenaInfoComp7Component.Comp7Keys.getSortingKeys (Runtime class dictionary)
- ArenaInfoComp7Component.Comp7Keys — INHERITS → enum.Enum (Runtime class __bases__)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- ArenaInfoComp7Component.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.exit (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.start (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.stop (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoComp7Component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoComp7Component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoComp7Component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoComp7Component.IBattleSessionProvider.invitations (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoComp7Component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoComp7Component.IBattleSessionProvider.shared (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaInfoComp7Component._SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaInfoComp7Component — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- ArenaInfoComp7Component — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:31Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 76 relationships.
