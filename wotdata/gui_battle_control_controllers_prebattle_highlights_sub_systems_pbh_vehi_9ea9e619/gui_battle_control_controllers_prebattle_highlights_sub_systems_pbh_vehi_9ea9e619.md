# gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover runtime API

- Module: gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:28Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AsyncEvent", 
    "AsyncReturn", 
    "AsyncScope", 
    "BasePbhSubSystem", 
    "BigWorld", 
    "BrokenPromiseError", 
    "IBattleSessionProvider", 
    "PbhVehicleAppearanceMover", 
    "TransformComponent", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "getPointTransformComponent", 
    "logging", 
    "typing", 
    "weakref", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope.registerObject

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "isReady", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.startFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.stopFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider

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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PbhVehicleAppearanceMover__getVehicleEntities", 
    "_PbhVehicleAppearanceMover__moveVehicles", 
    "_PbhVehicleAppearanceMover__resetVehiclePositions", 
    "_PbhVehicleAppearanceMover__sessionProvider", 
    "_vehiclesWaiter", 
    "clear", 
    "getPresentingVehiclesData", 
    "historicalOutfitCompliance", 
    "isReady", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__getVehicleEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_vehicle_apperance_mover.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__moveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_vehicle_apperance_mover.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__resetVehiclePositions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_vehicle_apperance_mover.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._vehiclesWaiter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_vehicle_apperance_mover.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_vehicle_apperance_mover.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.getPresentingVehiclesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_vehicle_apperance_mover.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.historicalOutfitCompliance

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_vehicle_apperance_mover.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.startFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_vehicle_apperance_mover.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.stopFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_vehicle_apperance_mover.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_vehicle_apperance_mover.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_vehicle_apperance_mover.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "position", 
    "rotation", 
    "rotationPYR", 
    "rotationYPR", 
    "scale", 
    "transform", 
    "worldPosition", 
    "worldRotation", 
    "worldRotationPYR", 
    "worldRotationYPR", 
    "worldScale", 
    "worldTransform"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.rotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.rotationPYR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.rotationYPR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.transform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldRotationPYR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldRotationYPR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldTransform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.getPointTransformComponent

- Kind: function
- Signature: (position, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "position", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent._cancel (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.destroy (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.is_set (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.set (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent.wait (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncEvent — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope.destroy (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope.registerObject (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.AsyncScope — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BasePbhSubSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__getVehicleEntities (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__moveVehicles (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__resetVehiclePositions (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover._vehiclesWaiter (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.getPresentingVehiclesData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.historicalOutfitCompliance (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.PbhVehicleAppearanceMover — INHERITS → gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.position (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.rotation (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.rotationPYR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.rotationYPR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.scale (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.transform (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldPosition (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldRotation (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldRotationPYR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldRotationYPR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldScale (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent.worldTransform (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover.TransformComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover — IMPORTS → typing (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_vehicle_apperance_mover — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:28Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 87 relationships.
