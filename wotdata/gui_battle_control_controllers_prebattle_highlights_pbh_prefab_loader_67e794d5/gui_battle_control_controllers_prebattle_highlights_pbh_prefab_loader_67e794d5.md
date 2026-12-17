# gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader runtime API

- Module: gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:26Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CGF", 
    "CallbackDelayer", 
    "Enum", 
    "IBattleSessionProvider", 
    "IPetSystemController", 
    "Math", 
    "PBHPrefabLoader", 
    "PetsConsts", 
    "PrefabLoaderStatus", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getPbhAnchorData", 
    "getPbhPetAnchorGo", 
    "getPbhSpacePrefab", 
    "logging"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer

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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider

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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "synergyPoints", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "petID", 
      "nameID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateBehavior"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFullScreen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_PBHPrefabLoader__getPetBattlePrefabByID", 
    "_PBHPrefabLoader__loadPets", 
    "_PBHPrefabLoader__onPrefabLoaded", 
    "_PBHPrefabLoader__petController", 
    "_PBHPrefabLoader__sessionProvider", 
    "_PBHPrefabLoader__togglePBHSpacePrefab", 
    "clear", 
    "loadPBHPrefab", 
    "reset", 
    "status"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__getPetBattlePrefabByID

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_prefab_loader.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__loadPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_prefab_loader.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__onPrefabLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_prefab_loader.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__togglePBHSpacePrefab

- Kind: method
- Signature: (self, activate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "activate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_prefab_loader.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_prefab_loader.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.loadPBHPrefab

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_prefab_loader.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_prefab_loader.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PetsConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CONFIG_NAME", 
    "PET", 
    "PETS", 
    "PET_BATTLE_PREFAB", 
    "PET_BONUSES", 
    "PET_BONUS_IDS", 
    "PET_BREED", 
    "PET_EVENTS", 
    "PET_EVENT_IDS", 
    "PET_ID", 
    "PET_NAMES", 
    "PET_NAMES_DEFAULT", 
    "PET_NAMES_DEFAULT_LOCKED", 
    "PET_NAMES_UNLOCKED", 
    "PET_NOT_IN_SHOP", 
    "PET_PREFAB", 
    "PET_PRICE", 
    "PET_SYNERGY_GROUP_ID", 
    "PET_TYPE", 
    "STOCK_NAMES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PrefabLoaderStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FAILED", 
    "INITIAL", 
    "LOADED", 
    "LOADING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader._logger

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

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.getPbhAnchorData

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
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_helpers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.getPbhPetAnchorGo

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
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.getPbhSpacePrefab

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
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_helpers.py", 
    "first_line": 122, 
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

- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum._convert (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.buyPet (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.changePet (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.showEventView (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.commandSender (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.petProxy (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.requester (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__getPetBattlePrefabByID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__loadPets (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__onPrefabLoaded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__togglePBHSpacePrefab (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.loadPBHPrefab (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.reset (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.status (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PetsConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PrefabLoaderStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader — IMPORTS → CGF (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader — IMPORTS → Math (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:26Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 100 relationships.
