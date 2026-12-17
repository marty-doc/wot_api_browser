# Placement runtime API

- Module: Placement
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:21Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### Placement

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AirDropEvent", 
    "AirdropType", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "IBattleSessionProvider", 
    "IPlacementHandler", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "Placement", 
    "_AirDropCmpHandler", 
    "_AirdropBotHandler", 
    "_AirdropLootHandler", 
    "_TYPE_TO_PLACEMENT", 
    "absolute_import", 
    "dependency", 
    "g_eventBus"
  ]
}

### Placement.AirDropEvent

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

### Placement.AirdropType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BOT", 
    "BOT_CLING", 
    "LOOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Placement.EVENT_BUS_SCOPE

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

### Placement.IBattleSessionProvider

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

### Placement.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider", 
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

### Placement.IPlacementHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onCreated", 
    "onDestroyed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Placement.IPlacementHandler.onCreated

- Kind: method
- Signature: (self, placement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IPlacementHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "placement"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/Placement.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Placement.IPlacementHandler.onDestroyed

- Kind: method
- Signature: (self, placement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IPlacementHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "placement"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/Placement.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Placement.LOG_DEBUG_DEV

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

### Placement.LOG_ERROR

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

### Placement.Placement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### Placement.Placement.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.Placement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/Placement.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Placement.Placement.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.Placement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/Placement.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Placement._AirDropCmpHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_AirDropCmpHandler__CMP_NAME", 
    "_AirDropCmpHandler__guiSessionProvider", 
    "_getAirdropCmp"
  ], 
  "bases": [
    "Placement.IPlacementHandler"
  ]
}

### Placement._AirDropCmpHandler._getAirdropCmp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement._AirDropCmpHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/Placement.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Placement._AirdropBotHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onCreated"
  ], 
  "bases": [
    "Placement._AirDropCmpHandler"
  ]
}

### Placement._AirdropBotHandler.onCreated

- Kind: method
- Signature: (self, placement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement._AirdropBotHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "placement"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/Placement.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Placement._AirdropLootHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onCreated", 
    "onDestroyed"
  ], 
  "bases": [
    "Placement._AirDropCmpHandler"
  ]
}

### Placement._AirdropLootHandler.onCreated

- Kind: method
- Signature: (self, placement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement._AirdropLootHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "placement"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/Placement.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Placement._AirdropLootHandler.onDestroyed

- Kind: method
- Signature: (self, placement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement._AirdropLootHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "placement"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/Placement.py", 
    "first_line": 46, 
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

- Placement.AirDropEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- Placement.AirdropType — INHERITS → __builtin__.object (Runtime class __bases__)
- Placement.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.exit (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.getCtx (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.start (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.stop (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_PROPERTY → Placement.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- Placement.IBattleSessionProvider — DECLARES_PROPERTY → Placement.IBattleSessionProvider.battleCache (Runtime property descriptor)
- Placement.IBattleSessionProvider — DECLARES_PROPERTY → Placement.IBattleSessionProvider.dynamic (Runtime property descriptor)
- Placement.IBattleSessionProvider — DECLARES_PROPERTY → Placement.IBattleSessionProvider.invitations (Runtime property descriptor)
- Placement.IBattleSessionProvider — DECLARES_PROPERTY → Placement.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- Placement.IBattleSessionProvider — DECLARES_PROPERTY → Placement.IBattleSessionProvider.shared (Runtime property descriptor)
- Placement.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- Placement.IPlacementHandler — DECLARES_METHOD → Placement.IPlacementHandler.onCreated (Runtime class dictionary)
- Placement.IPlacementHandler — DECLARES_METHOD → Placement.IPlacementHandler.onDestroyed (Runtime class dictionary)
- Placement.IPlacementHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- Placement.Placement — DECLARES_METHOD → Placement.Placement.onEnterWorld (Runtime class dictionary)
- Placement.Placement — DECLARES_METHOD → Placement.Placement.onLeaveWorld (Runtime class dictionary)
- Placement.Placement — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Placement._AirDropCmpHandler — DECLARES_METHOD → Placement._AirDropCmpHandler._getAirdropCmp (Runtime class dictionary)
- Placement._AirDropCmpHandler — INHERITS → Placement.IPlacementHandler (Runtime class __bases__)
- Placement._AirdropBotHandler — DECLARES_METHOD → Placement._AirdropBotHandler.onCreated (Runtime class dictionary)
- Placement._AirdropBotHandler — INHERITS → Placement._AirDropCmpHandler (Runtime class __bases__)
- Placement._AirdropLootHandler — DECLARES_METHOD → Placement._AirdropLootHandler.onCreated (Runtime class dictionary)
- Placement._AirdropLootHandler — DECLARES_METHOD → Placement._AirdropLootHandler.onDestroyed (Runtime class dictionary)
- Placement._AirdropLootHandler — INHERITS → Placement._AirDropCmpHandler (Runtime class __bases__)
- Placement — IMPORTS → BigWorld (Runtime module namespace reference)
- Placement — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:21Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 54 relationships.
