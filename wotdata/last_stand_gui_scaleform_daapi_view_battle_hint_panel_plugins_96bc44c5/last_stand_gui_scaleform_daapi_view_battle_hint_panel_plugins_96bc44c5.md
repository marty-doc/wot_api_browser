# last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:45Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "CommandMapping", 
    "HintData", 
    "HintPriority", 
    "IBattleSessionProvider", 
    "LSHelpPlugin", 
    "PreBattleHintPlugin", 
    "R", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getReadableKey", 
    "getVirtualKey", 
    "updatePlugins"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HintData(vKey, key, isKeyLong, messageLeft, messageRight, offsetX, offsetY, priority, reducedPanning, hintCtx, centeredMessage)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "centeredMessage", 
    "hintCtx", 
    "isKeyLong", 
    "key", 
    "messageLeft", 
    "messageRight", 
    "offsetX", 
    "offsetY", 
    "priority", 
    "reducedPanning", 
    "vKey"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HintData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HintData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.centeredMessage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.hintCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.isKeyLong

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageRight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetX

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetY

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.reducedPanning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.vKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE_COMMUNICATION", 
    "DEV_MAPS", 
    "DYN_SQUAD", 
    "HELP", 
    "MAPBOX", 
    "PILLBOX", 
    "QUESTS", 
    "RADAR", 
    "RESERVES", 
    "SIEGE", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LSHelpPlugin__sessionProvider", 
    "_canDisplayCustomHelpHint", 
    "_getHint", 
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin._canDisplayCustomHelpHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/hint_panel/plugins.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/hint_panel/plugins.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/hint_panel/plugins.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_PreBattleHintPlugin__battleComHintSettings", 
    "_PreBattleHintPlugin__callbackDelayer", 
    "_PreBattleHintPlugin__canDisplayBattleCommunicationHint", 
    "_PreBattleHintPlugin__canDisplayPersonalReservesActivationHint", 
    "_PreBattleHintPlugin__canDisplayQuestHint", 
    "_PreBattleHintPlugin__canDisplayVehicleHelpHint", 
    "_PreBattleHintPlugin__displayHint", 
    "_PreBattleHintPlugin__handleLoadView", 
    "_PreBattleHintPlugin__handlePressQuestBtn", 
    "_PreBattleHintPlugin__handleShowBtnHint", 
    "_PreBattleHintPlugin__hasVehicleHelpHint", 
    "_PreBattleHintPlugin__haveReqLevel", 
    "_PreBattleHintPlugin__helpHintSettings", 
    "_PreBattleHintPlugin__hintInQueue", 
    "_PreBattleHintPlugin__isActive", 
    "_PreBattleHintPlugin__isInDisplayPeriod", 
    "_PreBattleHintPlugin__onHintTimeCooldown", 
    "_PreBattleHintPlugin__onHintTimeOut", 
    "_PreBattleHintPlugin__onVehicleControlling", 
    "_PreBattleHintPlugin__questHintSettings", 
    "_PreBattleHintPlugin__reservesHintSettings", 
    "_PreBattleHintPlugin__updateHintCounterOnStart", 
    "_PreBattleHintPlugin__vehicleId", 
    "_canDisplayCustomHelpHint", 
    "_getHint", 
    "_makeHintData", 
    "isActive", 
    "isSuitable", 
    "lobbyContext", 
    "sessionProvider", 
    "setPeriod", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayBattleCommunicationHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayPersonalReservesActivationHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayQuestHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayVehicleHelpHint

- Kind: method
- Signature: (self, vTypeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__displayHint

- Kind: method
- Signature: (self, hintType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hintType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleLoadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handlePressQuestBtn

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleShowBtnHint

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__hasVehicleHelpHint

- Kind: method
- Signature: (self, vTypeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeCooldown

- Kind: method
- Signature: (self, lastHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lastHint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1094, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__updateHintCounterOnStart

- Kind: method
- Signature: (self, section, vehicle, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "section", 
      "vehicle", 
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._canDisplayCustomHelpHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._makeHintData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resourceRoot", 
      "priority", 
      "hintCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.getReadableKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.getVirtualKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.updatePlugins

- Kind: function
- Signature: (plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "plugins"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/hint_panel/plugins.py", 
    "first_line": 13, 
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

- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData._asdict (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData._make (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData._replace (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.centeredMessage (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.hintCtx (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.isKeyLong (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.key (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageLeft (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageRight (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetX (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetY (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.priority (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.reducedPanning (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.vKey (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin._canDisplayCustomHelpHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin._getHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin.isSuitable (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayBattleCommunicationHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayPersonalReservesActivationHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayQuestHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayVehicleHelpHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__displayHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleLoadView (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handlePressQuestBtn (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleShowBtnHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__hasVehicleHelpHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeCooldown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeOut (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__updateHintCounterOnStart (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._canDisplayCustomHelpHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._getHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._makeHintData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isSuitable (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.setPeriod (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.updateMapping (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins — IMPORTS → CommandMapping (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:45Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 84 relationships.
