# grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:38Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "CommandMapping", 
    "GrinchHelpPlugin", 
    "HintData", 
    "HintPriority", 
    "IBattleSessionProvider", 
    "R", 
    "SiegeIndicatorHintPlugin", 
    "absolute_import", 
    "backport", 
    "createPlugin", 
    "dependency", 
    "getReadableKey", 
    "getVirtualKey"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchHelpPlugin__sessionProvider", 
    "_canDisplayCustomHelpHint", 
    "_getHint", 
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin._canDisplayCustomHelpHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/hint_panel/plugins.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/hint_panel/plugins.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/hint_panel/plugins.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData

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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HintData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HintData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.centeredMessage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.hintCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.isKeyLong

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageRight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetX

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetY

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.reducedPanning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.vKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintPriority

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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider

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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_HINT_BATTLES_COOLDOWN", 
    "_HINT_DAY_COOLDOWN", 
    "_SiegeIndicatorHintPlugin__areOtherIndicatorsShown", 
    "_SiegeIndicatorHintPlugin__checkVehicleSuitability", 
    "_SiegeIndicatorHintPlugin__getSuitableSetting", 
    "_SiegeIndicatorHintPlugin__onHintTimeOut", 
    "_SiegeIndicatorHintPlugin__onHintUsed", 
    "_SiegeIndicatorHintPlugin__onPostMortemSwitched", 
    "_SiegeIndicatorHintPlugin__onRespawnBaseMoving", 
    "_SiegeIndicatorHintPlugin__onTryBustleFeedSwitch", 
    "_SiegeIndicatorHintPlugin__onTryRechargeableNitroActivate", 
    "_SiegeIndicatorHintPlugin__onTryRocketAccelerationActivate", 
    "_SiegeIndicatorHintPlugin__onTryStagedJetBoostersActivate", 
    "_SiegeIndicatorHintPlugin__onTryWheeledDashActivate", 
    "_SiegeIndicatorHintPlugin__onVehicleControlling", 
    "_SiegeIndicatorHintPlugin__onVehicleStateUpdated", 
    "_SiegeIndicatorHintPlugin__updateDestroyed", 
    "_SiegeIndicatorHintPlugin__updateHint", 
    "_getHint", 
    "isSuitable", 
    "sessionProvider", 
    "setPeriod", 
    "settingsCore", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__areOtherIndicatorsShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__checkVehicleSuitability

- Kind: method
- Signature: (self, vTypeDesc, isPillboxVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vTypeDesc", 
      "isPillboxVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__getSuitableSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onPostMortemSwitched

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryBustleFeedSwitch

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRechargeableNitroActivate

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRocketAccelerationActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryStagedJetBoostersActivate

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryWheeledDashActivate

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateDestroyed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.createPlugin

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
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/hint_panel/plugins.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.getReadableKey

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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.getVirtualKey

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin._canDisplayCustomHelpHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin._getHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin.isSuitable (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData._asdict (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData._make (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData._replace (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.centeredMessage (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.hintCtx (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.isKeyLong (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.key (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageLeft (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageRight (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetX (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetY (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.priority (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.reducedPanning (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.vKey (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__areOtherIndicatorsShown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__checkVehicleSuitability (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__getSuitableSetting (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintTimeOut (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintUsed (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onPostMortemSwitched (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onRespawnBaseMoving (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryBustleFeedSwitch (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRechargeableNitroActivate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRocketAccelerationActivate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryStagedJetBoostersActivate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryWheeledDashActivate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleControlling (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateDestroyed (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._getHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.isSuitable (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.setPeriod (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.updateMapping (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins — IMPORTS → CommandMapping (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:38Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 84 relationships.
