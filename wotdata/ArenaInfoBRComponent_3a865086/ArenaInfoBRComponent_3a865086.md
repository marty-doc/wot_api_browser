# ArenaInfoBRComponent runtime API

- Module: ArenaInfoBRComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:30Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### ArenaInfoBRComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AirDropEvent", 
    "ArenaInfoBRComponent", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "GenericComponents", 
    "IBattleSessionProvider", 
    "LOG_DEBUG_DEV", 
    "List", 
    "absolute_import", 
    "dependency", 
    "functools", 
    "g_eventBus", 
    "vehicles"
  ]
}

### ArenaInfoBRComponent.AirDropEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AIR_DROP_ENTERED", 
    "AIR_DROP_LANDED", 
    "AIR_DROP_LEFT", 
    "AIR_DROP_NXT_SPAWNED", 
    "AIR_DROP_SPAWNED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### ArenaInfoBRComponent.ArenaInfoBRComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ArenaInfoBRComponent__guiSessionProvider", 
    "_ArenaInfoBRComponent__launch", 
    "_ArenaInfoBRComponent__showGuiMarker", 
    "_onAvatarReady", 
    "battleRoyaleComponent", 
    "notifyLaunchPosition", 
    "onLeaveWorld", 
    "set_defeatedTeams", 
    "set_isRespawnTimeFinished", 
    "set_nextDropWave"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### ArenaInfoBRComponent.ArenaInfoBRComponent._ArenaInfoBRComponent__launch

- Kind: method
- Signature: (self, equipment, position, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "equipment", 
      "position", 
      "duration"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ArenaInfoBRComponent.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoBRComponent.ArenaInfoBRComponent._ArenaInfoBRComponent__showGuiMarker

- Kind: method
- Signature: (self, equipment, position, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "equipment", 
      "position", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ArenaInfoBRComponent.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoBRComponent.ArenaInfoBRComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ArenaInfoBRComponent.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoBRComponent.ArenaInfoBRComponent.battleRoyaleComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

### ArenaInfoBRComponent.ArenaInfoBRComponent.notifyLaunchPosition

- Kind: method
- Signature: (self, equipmentId, position, launchTime, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "equipmentId", 
      "position", 
      "launchTime", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ArenaInfoBRComponent.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoBRComponent.ArenaInfoBRComponent.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ArenaInfoBRComponent.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### ArenaInfoBRComponent.ArenaInfoBRComponent.set_defeatedTeams

- Kind: method
- Signature: (self, _prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ArenaInfoBRComponent.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoBRComponent.ArenaInfoBRComponent.set_isRespawnTimeFinished

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ArenaInfoBRComponent.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoBRComponent.ArenaInfoBRComponent.set_nextDropWave

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ArenaInfoBRComponent.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoBRComponent.CallbackDelayer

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

### ArenaInfoBRComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer", 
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

### ArenaInfoBRComponent.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer", 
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

### ArenaInfoBRComponent.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer", 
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

### ArenaInfoBRComponent.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer", 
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

### ArenaInfoBRComponent.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer", 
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

### ArenaInfoBRComponent.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer", 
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

### ArenaInfoBRComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### ArenaInfoBRComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoBRComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

### ArenaInfoBRComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

### ArenaInfoBRComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoBRComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

### ArenaInfoBRComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoBRComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ArenaInfoBRComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

### ArenaInfoBRComponent.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaInfoBRComponent.IBattleSessionProvider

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

### ArenaInfoBRComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider", 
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

### ArenaInfoBRComponent.LOG_DEBUG_DEV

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

### ArenaInfoBRComponent.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ArenaInfoBRComponent.AirDropEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent._ArenaInfoBRComponent__launch (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent._ArenaInfoBRComponent__showGuiMarker (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent._onAvatarReady (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent.notifyLaunchPosition (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent.onLeaveWorld (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent.set_defeatedTeams (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent.set_isRespawnTimeFinished (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent.set_nextDropWave (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_PROPERTY → ArenaInfoBRComponent.ArenaInfoBRComponent.battleRoyaleComponent (Runtime property descriptor)
- ArenaInfoBRComponent.ArenaInfoBRComponent — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- ArenaInfoBRComponent.ArenaInfoBRComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoBRComponent.CallbackDelayer — DECLARES_METHOD → ArenaInfoBRComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer — DECLARES_METHOD → ArenaInfoBRComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer — DECLARES_METHOD → ArenaInfoBRComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer — DECLARES_METHOD → ArenaInfoBRComponent.CallbackDelayer.destroy (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer — DECLARES_METHOD → ArenaInfoBRComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer — DECLARES_METHOD → ArenaInfoBRComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_METHOD → ArenaInfoBRComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_METHOD → ArenaInfoBRComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_METHOD → ArenaInfoBRComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_METHOD → ArenaInfoBRComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_PROPERTY → ArenaInfoBRComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_PROPERTY → ArenaInfoBRComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_PROPERTY → ArenaInfoBRComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_PROPERTY → ArenaInfoBRComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- ArenaInfoBRComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoBRComponent.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.start (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoBRComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoBRComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoBRComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoBRComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoBRComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoBRComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaInfoBRComponent.List — INHERITS → __builtin__.list (Runtime class __bases__)
- ArenaInfoBRComponent.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- ArenaInfoBRComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- ArenaInfoBRComponent — IMPORTS → CGF (Runtime module namespace reference)
- ArenaInfoBRComponent — IMPORTS → GenericComponents (Runtime module namespace reference)
- ArenaInfoBRComponent — IMPORTS → functools (Runtime module namespace reference)
- ArenaInfoBRComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- ArenaInfoBRComponent — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:30Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 73 relationships.
