# gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:29Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AllySortedIDsComposer", 
    "BiSortedIDsComposer", 
    "EnemySortedIDsComposer", 
    "IBattleSessionProvider", 
    "ICONS_SIZES", 
    "ISortedIDsComposer", 
    "MAX_GRADE_ID", 
    "PrestigeConstants", 
    "TeamsCorrelationIDsComposer", 
    "TeamsSortedIDsComposer", 
    "TotalStatsComposer", 
    "VehicleInfoComponent", 
    "VehicleStatsComponent", 
    "VehicleStatusComponent", 
    "VehiclesExchangeBlock", 
    "VehiclesSortedIDsComposer", 
    "absolute_import", 
    "broker", 
    "buildBadge", 
    "dependency", 
    "vos_collections"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer.addSortIDs

- Kind: method
- Signature: (self, isEnemy, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isEnemy", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer", 
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer.addSortIDs

- Kind: method
- Signature: (self, isEnemy, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isEnemy", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer.addSortIDs

- Kind: method
- Signature: (self, isEnemy, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isEnemy", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ICONS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X232", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X550", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer.addSortIDs

- Kind: method
- Signature: (self, isEnemy, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isEnemy", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.MAX_GRADE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.PrestigeConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRADES_NUMBER", 
    "GRADE_MIN_LEVEL", 
    "MAX_GRADE_MARK_ID", 
    "PRESTIGE_MAX_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsCorrelationIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsSortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_stats", 
    "addTotalStats", 
    "clear", 
    "compose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.addTotalStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.compose

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehicleInfoComponent__sessionProvider", 
    "_data", 
    "addVehicleInfo", 
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.addVehicleInfo

- Kind: method
- Signature: (self, vInfoVO, overrides)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInfoVO", 
      "overrides"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent.addStats

- Kind: method
- Signature: (self, vStatsVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vStatsVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_dogTag", 
    "_idsComposers", 
    "_statsComposers", 
    "_status", 
    "_vehicleID", 
    "addSortIDs", 
    "addTotalStats", 
    "addVehicleInfo", 
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addSortIDs

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addTotalStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addVehicleInfo

- Kind: method
- Signature: (self, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfoVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_idsComposers", 
    "_statsComposers", 
    "addSortIDs", 
    "addTotalStats", 
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.addSortIDs

- Kind: method
- Signature: (self, arenaDP, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.addTotalStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "addSortIDs", 
    "removeObserverIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer", 
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer.addSortIDs

- Kind: method
- Signature: (self, isEnemy, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isEnemy", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer.removeObserverIDs

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.buildBadge

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "badgeID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/badges.py", 
    "first_line": 8, 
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

- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ICONS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.PrestigeConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsCorrelationIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsSortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.compose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent.addStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer.removeObserverIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle — IMPORTS → gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:29Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 77 relationships.
