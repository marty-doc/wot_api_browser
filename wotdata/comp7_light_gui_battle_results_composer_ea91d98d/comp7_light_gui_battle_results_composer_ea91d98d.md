# comp7_light.gui.battle_results.composer runtime API

- Module: comp7_light.gui.battle_results.composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:48Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### comp7_light.gui.battle_results.composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleResults", 
    "Comp7LightStatsComposer", 
    "IBattleSessionProvider", 
    "StatsComposer", 
    "absolute_import", 
    "comp7_light_templates", 
    "dependency", 
    "pushNoBattleResultsDataMessage", 
    "showBattleResultsWindow", 
    "templates", 
    "typing"
  ]
}

### comp7_light.gui.battle_results.composer.BattleResults

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleResults(results, reusable)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "results", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7_light.gui.battle_results.composer.BattleResults._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.BattleResults", 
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

### comp7_light.gui.battle_results.composer.BattleResults._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleResults object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.BattleResults", 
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

### comp7_light.gui.battle_results.composer.BattleResults._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleResults object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.BattleResults", 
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

### comp7_light.gui.battle_results.composer.BattleResults.results

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_results.composer.BattleResults"
}

### comp7_light.gui.battle_results.composer.BattleResults.reusable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_results.composer.BattleResults"
}

### comp7_light.gui.battle_results.composer.Comp7LightStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LightStatsComposer__sessionProvider", 
    "_getBattlePassBlock", 
    "getResults", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### comp7_light.gui.battle_results.composer.Comp7LightStatsComposer._getBattlePassBlock

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.Comp7LightStatsComposer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/battle_results/composer.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.Comp7LightStatsComposer.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.Comp7LightStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/battle_results/composer.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.Comp7LightStatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.Comp7LightStatsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/battle_results/composer.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.Comp7LightStatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.Comp7LightStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/battle_results/composer.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.Comp7LightStatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.Comp7LightStatsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "results", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/battle_results/composer.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.IBattleSessionProvider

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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.IBattleSessionProvider", 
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

### comp7_light.gui.battle_results.composer.StatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_block", 
    "_getBattlePassBlock", 
    "_registerTabs", 
    "clear", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

### comp7_light.gui.battle_results.composer.StatsComposer._getBattlePassBlock

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.StatsComposer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/composer.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.StatsComposer._registerTabs

- Kind: method
- Signature: (self, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.StatsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/composer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.StatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.StatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/composer.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.StatsComposer.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.StatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/composer.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.StatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.StatsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/composer.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.StatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.StatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/composer.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.StatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.composer.StatsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "results", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/composer.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.pushNoBattleResultsDataMessage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.composer.showBattleResultsWindow

- Kind: function
- Signature: (arenaUniqueID, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arenaUniqueID", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2950, 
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

- comp7_light.gui.battle_results.composer.BattleResults — DECLARES_METHOD → comp7_light.gui.battle_results.composer.BattleResults._asdict (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.BattleResults — DECLARES_METHOD → comp7_light.gui.battle_results.composer.BattleResults._make (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.BattleResults — DECLARES_METHOD → comp7_light.gui.battle_results.composer.BattleResults._replace (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.BattleResults — DECLARES_PROPERTY → comp7_light.gui.battle_results.composer.BattleResults.results (Runtime property descriptor)
- comp7_light.gui.battle_results.composer.BattleResults — DECLARES_PROPERTY → comp7_light.gui.battle_results.composer.BattleResults.reusable (Runtime property descriptor)
- comp7_light.gui.battle_results.composer.BattleResults — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7_light.gui.battle_results.composer.Comp7LightStatsComposer — DECLARES_METHOD → comp7_light.gui.battle_results.composer.Comp7LightStatsComposer._getBattlePassBlock (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.Comp7LightStatsComposer — DECLARES_METHOD → comp7_light.gui.battle_results.composer.Comp7LightStatsComposer.getResults (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.Comp7LightStatsComposer — DECLARES_METHOD → comp7_light.gui.battle_results.composer.Comp7LightStatsComposer.onResultsPosted (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.Comp7LightStatsComposer — DECLARES_METHOD → comp7_light.gui.battle_results.composer.Comp7LightStatsComposer.onShowResults (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.Comp7LightStatsComposer — DECLARES_METHOD → comp7_light.gui.battle_results.composer.Comp7LightStatsComposer.setResults (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.Comp7LightStatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7_light.gui.battle_results.composer.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_PROPERTY → comp7_light.gui.battle_results.composer.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_PROPERTY → comp7_light.gui.battle_results.composer.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_PROPERTY → comp7_light.gui.battle_results.composer.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_PROPERTY → comp7_light.gui.battle_results.composer.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_PROPERTY → comp7_light.gui.battle_results.composer.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — DECLARES_PROPERTY → comp7_light.gui.battle_results.composer.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_light.gui.battle_results.composer.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7_light.gui.battle_results.composer.StatsComposer._getBattlePassBlock (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7_light.gui.battle_results.composer.StatsComposer._registerTabs (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7_light.gui.battle_results.composer.StatsComposer.clear (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7_light.gui.battle_results.composer.StatsComposer.getVO (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7_light.gui.battle_results.composer.StatsComposer.onResultsPosted (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7_light.gui.battle_results.composer.StatsComposer.onShowResults (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7_light.gui.battle_results.composer.StatsComposer.setResults (Runtime class dictionary)
- comp7_light.gui.battle_results.composer.StatsComposer — INHERITS → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- comp7_light.gui.battle_results.composer — IMPORTS → comp7_light.gui.battle_results.templates.comp7_light_templates (Runtime module namespace reference)
- comp7_light.gui.battle_results.composer — IMPORTS → gui.battle_results.templates (Runtime module namespace reference)
- comp7_light.gui.battle_results.composer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.battle_results.composer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:48Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 60 relationships.
