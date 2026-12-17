# fun_random.helpers.tips runtime API

- Module: fun_random.helpers.tips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:21Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### fun_random.helpers.tips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FunRandomTipsCriteria", 
    "FunSubModesWatcher", 
    "IBattleSessionProvider", 
    "R", 
    "TipData", 
    "TipsCriteria", 
    "absolute_import", 
    "dependency", 
    "hasBattleSubMode", 
    "random"
  ]
}

### fun_random.helpers.tips.FunRandomTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_FunRandomTipsCriteria__sessionProvider", 
    "_getTipsValidator", 
    "find"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.helpers.tips.FunRandomTipsCriteria._getTipsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunRandomTipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/tips.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.FunRandomTipsCriteria.find

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunRandomTipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.helpers.tips.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.helpers.tips.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.IBattleSessionProvider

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

### fun_random.helpers.tips.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

### fun_random.helpers.tips.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

### fun_random.helpers.tips.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

### fun_random.helpers.tips.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

### fun_random.helpers.tips.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

### fun_random.helpers.tips.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

### fun_random.helpers.tips.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider", 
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

### fun_random.helpers.tips.TipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isValid"
  ], 
  "bases": [
    "helpers.tips._BattleLoadingTipData"
  ]
}

### fun_random.helpers.tips.TipData.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.TipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/tips.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.tips.TipsCriteria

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

### fun_random.helpers.tips.TipsCriteria._findRandomTip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.TipsCriteria", 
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

### fun_random.helpers.tips.TipsCriteria._getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.TipsCriteria", 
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

### fun_random.helpers.tips.TipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.TipsCriteria", 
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

### fun_random.helpers.tips.TipsCriteria._getTipsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.TipsCriteria", 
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

### fun_random.helpers.tips.TipsCriteria._suitableTipPredicate

- Kind: method
- Signature: (self, tip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.TipsCriteria", 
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

### fun_random.helpers.tips.TipsCriteria.find

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.TipsCriteria", 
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

### fun_random.helpers.tips.TipsCriteria.setContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.tips.TipsCriteria", 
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

### fun_random.helpers.tips.hasBattleSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 53, 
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

- fun_random.helpers.tips.FunRandomTipsCriteria — DECLARES_METHOD → fun_random.helpers.tips.FunRandomTipsCriteria._getTipsValidator (Runtime class dictionary)
- fun_random.helpers.tips.FunRandomTipsCriteria — DECLARES_METHOD → fun_random.helpers.tips.FunRandomTipsCriteria.find (Runtime class dictionary)
- fun_random.helpers.tips.FunRandomTipsCriteria — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.helpers.tips.FunRandomTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — DECLARES_METHOD → fun_random.helpers.tips.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.exit (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.getCtx (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.start (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.stop (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → fun_random.helpers.tips.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → fun_random.helpers.tips.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → fun_random.helpers.tips.IBattleSessionProvider.battleCache (Runtime property descriptor)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → fun_random.helpers.tips.IBattleSessionProvider.dynamic (Runtime property descriptor)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → fun_random.helpers.tips.IBattleSessionProvider.invitations (Runtime property descriptor)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → fun_random.helpers.tips.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- fun_random.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → fun_random.helpers.tips.IBattleSessionProvider.shared (Runtime property descriptor)
- fun_random.helpers.tips.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.helpers.tips.TipData — DECLARES_METHOD → fun_random.helpers.tips.TipData.isValid (Runtime class dictionary)
- fun_random.helpers.tips.TipData — INHERITS → helpers.tips._BattleLoadingTipData (Runtime class __bases__)
- fun_random.helpers.tips.TipsCriteria — DECLARES_METHOD → fun_random.helpers.tips.TipsCriteria._findRandomTip (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria — DECLARES_METHOD → fun_random.helpers.tips.TipsCriteria._getArenaGuiType (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria — DECLARES_METHOD → fun_random.helpers.tips.TipsCriteria._getTargetList (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria — DECLARES_METHOD → fun_random.helpers.tips.TipsCriteria._getTipsValidator (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria — DECLARES_METHOD → fun_random.helpers.tips.TipsCriteria._suitableTipPredicate (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria — DECLARES_METHOD → fun_random.helpers.tips.TipsCriteria.find (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria — DECLARES_METHOD → fun_random.helpers.tips.TipsCriteria.setContext (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.helpers.tips — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.helpers.tips — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:21Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 68 relationships.
