# battle_royale.abilities.thunder_strike runtime API

- Module: battle_royale.abilities.thunder_strike
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:54Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### battle_royale.abilities.thunder_strike

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "ComponentProperty", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "List", 
    "Math", 
    "ThunderStrike", 
    "ThunderStrikeLoader", 
    "ThunderStrikeSystem", 
    "ThunderStrikeVisualizer", 
    "absolute_import", 
    "dependency", 
    "registerComponent", 
    "vehicles"
  ]
}

### battle_royale.abilities.thunder_strike.CallbackDelayer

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

### battle_royale.abilities.thunder_strike.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer", 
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

### battle_royale.abilities.thunder_strike.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer", 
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

### battle_royale.abilities.thunder_strike.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer", 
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

### battle_royale.abilities.thunder_strike.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer", 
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

### battle_royale.abilities.thunder_strike.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer", 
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

### battle_royale.abilities.thunder_strike.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer", 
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

### battle_royale.abilities.thunder_strike.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.thunder_strike.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

### battle_royale.abilities.thunder_strike.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

### battle_royale.abilities.thunder_strike.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

### battle_royale.abilities.thunder_strike.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider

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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider", 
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

### battle_royale.abilities.thunder_strike.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.abilities.thunder_strike.List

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

### battle_royale.abilities.thunder_strike.ThunderStrike

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "hitThunderStrike"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battle_royale.abilities.thunder_strike.ThunderStrike.hitThunderStrike

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrike", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ThunderStrike.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ThunderStrikeLoader__guiSessionProvider", 
    "_ThunderStrikeLoader__isAttackerAlly", 
    "_ThunderStrikeLoader__launch", 
    "_ThunderStrikeLoader__onPrefabLoaded", 
    "_ThunderStrikeLoader__onUpdateObservedVehicleData", 
    "_ThunderStrikeLoader__processHit", 
    "_ThunderStrikeLoader__removePrefab", 
    "_ThunderStrikeLoader__showGuiMarker", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__isAttackerAlly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/thunder_strike.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__launch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/thunder_strike.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__onPrefabLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/thunder_strike.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__onUpdateObservedVehicleData

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/thunder_strike.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__processHit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/thunder_strike.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__removePrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/thunder_strike.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__showGuiMarker

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/thunder_strike.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/thunder_strike.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/thunder_strike.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ThunderStrikeSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Reactions", 
    "ThunderLoaderActivated", 
    "ThunderLoaderDeactivated", 
    "ThunderStrikeActivated", 
    "update", 
    "visualizeThunderStrike"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale.abilities.thunder_strike.ThunderStrikeSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/thunder_strike.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ThunderStrikeSystem.visualizeThunderStrike

- Kind: method
- Signature: (self, _, __, go, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "_", 
      "__", 
      "go", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/thunder_strike.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.thunder_strike.ThunderStrikeVisualizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "strikePrefab"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.thunder_strike.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- battle_royale.abilities.thunder_strike.CallbackDelayer — DECLARES_METHOD → battle_royale.abilities.thunder_strike.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer — DECLARES_METHOD → battle_royale.abilities.thunder_strike.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer — DECLARES_METHOD → battle_royale.abilities.thunder_strike.CallbackDelayer.delayCallback (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer — DECLARES_METHOD → battle_royale.abilities.thunder_strike.CallbackDelayer.destroy (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer — DECLARES_METHOD → battle_royale.abilities.thunder_strike.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer — DECLARES_METHOD → battle_royale.abilities.thunder_strike.CallbackDelayer.stopCallback (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ComponentProperty — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__isAttackerAlly (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__launch (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__onPrefabLoaded (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__onUpdateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__processHit (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__removePrefab (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__showGuiMarker (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader.activate (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader.deactivate (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrikeSystem — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeSystem.update (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeSystem — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeSystem.visualizeThunderStrike (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrikeVisualizer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrike — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrike.hitThunderStrike (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrike — INHERITS → BigWorld.Entity (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrike — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.abilities.thunder_strike — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.abilities.thunder_strike — IMPORTS → CGF (Runtime module namespace reference)
- battle_royale.abilities.thunder_strike — IMPORTS → Math (Runtime module namespace reference)
- battle_royale.abilities.thunder_strike — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.thunder_strike — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:54Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 73 relationships.
