# last_stand.gui.battle_control.controllers.battle_gui_controller_base runtime API

- Module: last_stand.gui.battle_control.controllers.battle_gui_controller_base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:11Z
- Symbols: 111
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.controllers.battle_gui_controller_base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "Event", 
    "EventBattleGoal", 
    "EventManager", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "LSArenaPhasesComponent", 
    "LSBattleGUIControllerBase", 
    "VEHICLE_VIEW_STATE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "isPlayerAvatar", 
    "logging", 
    "typing"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventBattleGoal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController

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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider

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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent._onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent._setupEnvironment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInstant"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.cleanBCMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.getInstance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.hideVehicleOnMinimap

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.isLastPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_activeEnvironment

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_activePhase

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_timeLeft

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_BATTLE_GOALS_WITHOUT_TIMER", 
    "_TIME_TO_END_NOTIFY", 
    "_UPDATE_PERIOD", 
    "_getAliveAllyVehicles", 
    "_getHintParams", 
    "_getRelevantGoal", 
    "_isPlayerVehicle", 
    "_onHideBattleHint", 
    "_onPhaseChanged", 
    "_onPhaseTimeChanged", 
    "_removeBattleCommunicationMarkers", 
    "_showRelevantBattleHint", 
    "_update", 
    "_updateBuff", 
    "addVehicleMarkerIcon", 
    "applyBuff", 
    "arenaPhases", 
    "battleHintsCtrl", 
    "currentGoal", 
    "getControllerID", 
    "guiSessionProvider", 
    "isVehicleHidden", 
    "isVehicleInvulnerable", 
    "onFactorsReady", 
    "removeVehicleMarkerIcon", 
    "setVehicleHidden", 
    "setVehicleInvulnerable", 
    "startControl", 
    "stopControl", 
    "unApplyBuff", 
    "vehicleMarkerIcons"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._getAliveAllyVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._getHintParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._getRelevantGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._isPlayerVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._onHideBattleHint

- Kind: method
- Signature: (self, battleHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleHint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._onPhaseChanged

- Kind: method
- Signature: (self, arenaPhases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaPhases"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._onPhaseTimeChanged

- Kind: method
- Signature: (self, timeLeft, prev, lastPhase, isTimerAlarmEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "prev", 
      "lastPhase", 
      "isTimerAlarmEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._removeBattleCommunicationMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._showRelevantBattleHint

- Kind: method
- Signature: (self, prevGoal, newGoal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevGoal", 
      "newGoal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._updateBuff

- Kind: method
- Signature: (self, isActive, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isActive", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.addVehicleMarkerIcon

- Kind: method
- Signature: (self, vehicleID, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "iconName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.applyBuff

- Kind: method
- Signature: (self, data, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.arenaPhases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.battleHintsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.currentGoal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.isVehicleHidden

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.isVehicleInvulnerable

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.onFactorsReady

- Kind: method
- Signature: (self, vehicleID, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.removeVehicleMarkerIcon

- Kind: method
- Signature: (self, vehicleID, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "iconName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.setVehicleHidden

- Kind: method
- Signature: (self, vehicleID, isHidden)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isHidden"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.setVehicleInvulnerable

- Kind: method
- Signature: (self, vehicleID, isInvulnerable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isInvulnerable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.unApplyBuff

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.vehicleMarkerIcons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.VEHICLE_VIEW_STATE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base._logger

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

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller_base.isPlayerAvatar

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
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

- last_stand.gui.battle_control.controllers.battle_gui_controller_base.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventBattleGoal — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager.clear (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager.register (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager.hasAnyListener (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.Event — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.Event.clear (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSArenaPhasesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._getAliveAllyVehicles (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._getHintParams (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._getRelevantGoal (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._isPlayerVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._onHideBattleHint (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._onPhaseChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._removeBattleCommunicationMarkers (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._showRelevantBattleHint (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._update (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase._updateBuff (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.addVehicleMarkerIcon (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.applyBuff (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.getControllerID (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.isVehicleHidden (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.isVehicleInvulnerable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.onFactorsReady (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.removeVehicleMarkerIcon (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.setVehicleHidden (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.setVehicleInvulnerable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.startControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.unApplyBuff (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.arenaPhases (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.battleHintsCtrl (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.currentGoal (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase.vehicleMarkerIcons (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.VEHICLE_VIEW_STATE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base.VEHICLE_VIEW_STATE — INHERITS → gui.battle_control.battle_constants.VEHICLE_VIEW_STATE (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base — IMPORTS → BattleReplay (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base — IMPORTS → logging (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.battle_gui_controller_base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:11Z | runtime_introspection | Read-only REPL inventory: 111 symbols and 117 relationships.
