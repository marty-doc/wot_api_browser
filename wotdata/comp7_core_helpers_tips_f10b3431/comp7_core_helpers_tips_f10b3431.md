# comp7_core.helpers.tips runtime API

- Module: comp7_core.helpers.tips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:43Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### comp7_core.helpers.tips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Comp7BaseTipsCriteria", 
    "IBattleSessionProvider", 
    "SubMode", 
    "TipsCriteria", 
    "_COMP7_NIGHT_MAPS_TIPS_PATTERN", 
    "_comp7NightMapsTips", 
    "absolute_import", 
    "dependency", 
    "readTips", 
    "typing"
  ]
}

### comp7_core.helpers.tips.Comp7BaseTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getRegularTips", 
    "_getSubModeTips", 
    "_getTargetList", 
    "_sessionProvider"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### comp7_core.helpers.tips.Comp7BaseTipsCriteria._getRegularTips

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.Comp7BaseTipsCriteria", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/helpers/tips.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.Comp7BaseTipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/helpers/tips.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.helpers.tips.Comp7BaseTipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.Comp7BaseTipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/helpers/tips.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.helpers.tips.IBattleSessionProvider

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

### comp7_core.helpers.tips.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider", 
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

### comp7_core.helpers.tips.SubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NIGHT_MAPS", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_core.helpers.tips.TipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ctx", 
    "_findRandomTip", 
    "_getArenaGuiType", 
    "_getTargetList", 
    "_getTipsValidator", 
    "_suitableTipPredicate", 
    "_tipsValidator", 
    "find", 
    "setContext"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.helpers.tips.TipsCriteria._findRandomTip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/tips.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.helpers.tips.TipsCriteria._getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/tips.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.helpers.tips.TipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/tips.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.helpers.tips.TipsCriteria._getTipsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/tips.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.helpers.tips.TipsCriteria._suitableTipPredicate

- Kind: method
- Signature: (self, tip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/tips.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.helpers.tips.TipsCriteria.find

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/tips.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.helpers.tips.TipsCriteria.setContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/tips.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.helpers.tips._COMP7_NIGHT_MAPS_TIPS_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_core.helpers.tips.readTips

- Kind: function
- Signature: (pattern)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pattern"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/tips.py", 
    "first_line": 278, 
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

- comp7_core.helpers.tips.Comp7BaseTipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.Comp7BaseTipsCriteria._getRegularTips (Runtime class dictionary)
- comp7_core.helpers.tips.Comp7BaseTipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips (Runtime class dictionary)
- comp7_core.helpers.tips.Comp7BaseTipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.Comp7BaseTipsCriteria._getTargetList (Runtime class dictionary)
- comp7_core.helpers.tips.Comp7BaseTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.helpers.tips.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.helpers.tips.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.helpers.tips.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.helpers.tips.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.helpers.tips.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.helpers.tips.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.helpers.tips.SubMode — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria._findRandomTip (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria._getArenaGuiType (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria._getTargetList (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria._getTipsValidator (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria._suitableTipPredicate (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria.find (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria.setContext (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.helpers.tips — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_core.helpers.tips — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:43Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 51 relationships.
