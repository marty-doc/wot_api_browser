# gui.mods.mod_m_auto_repair runtime API

- Module: gui.mods.mod_m_auto_repair
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:55Z
- Symbols: 336
- Resources: 0

## Runtime symbols

### gui.mods.mod_m_auto_repair

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AutoTrackRepair", 
    "BigWorld", 
    "CHECK_INTERVAL", 
    "DAMAGED_MODULE_STATES", 
    "EXTINGUISHER_TAG", 
    "IBattleSessionProvider", 
    "MANUAL_EXTINGUISHER_ID", 
    "PlayerAvatar", 
    "REPAIR_EQUIPMENT_IDS", 
    "REPAIR_TAG", 
    "TRACK_STATES", 
    "WAIT_INTERVAL", 
    "_mautorepair_on_enter_world", 
    "_mautorepair_on_leave_world", 
    "auto_repair_mod", 
    "dependency"
  ]
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_find_equipment_keys", 
    "_fire_state", 
    "_get_controller", 
    "_get_damaged_modules", 
    "_get_player_vehicle", 
    "_is_on_arena", 
    "_read_flag", 
    "_scan_equipment", 
    "_schedule", 
    "_stop_monitoring", 
    "_tick", 
    "_try_extinguish", 
    "_try_repair", 
    "_use_equipment", 
    "reset", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._find_equipment_keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "controller", 
      "tag", 
      "equipment_ids"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._fire_state

- Kind: method
- Signature: (player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "player", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._get_controller

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._get_damaged_modules

- Kind: method
- Signature: (player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "player"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._get_player_vehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._is_on_arena

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._read_flag

- Kind: method
- Signature: (obj, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "obj", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._scan_equipment

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._schedule

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._stop_monitoring

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._try_extinguish

- Kind: method
- Signature: (self, player, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "controller"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._try_repair

- Kind: method
- Signature: (self, player, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "controller"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._use_equipment

- Kind: method
- Signature: (player, controller, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "player", 
      "controller", 
      "keys"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.CHECK_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_auto_repair.EXTINGUISHER_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider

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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider", 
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

### gui.mods.mod_m_auto_repair.MANUAL_EXTINGUISHER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 289, 
  "attribute_names": [
    "_PlayerAvatar__applyTimeAndWeatherSettings", 
    "_PlayerAvatar__cancelWaitingForCharge", 
    "_PlayerAvatar__cantMoveCriticals", 
    "_PlayerAvatar__cantShootCriticals", 
    "_PlayerAvatar__clearTimedOutShooting", 
    "_PlayerAvatar__controlAnotherVehicleAfteraction", 
    "_PlayerAvatar__controlAnotherVehicleWait", 
    "_PlayerAvatar__couldToggleGUIVisibility", 
    "_PlayerAvatar__createFakeCameraMatrix", 
    "_PlayerAvatar__damageInfoCriticals", 
    "_PlayerAvatar__damageInfoDestructions", 
    "_PlayerAvatar__damageInfoHealings", 
    "_PlayerAvatar__damageInfoNoNotification", 
    "_PlayerAvatar__destroyGUI", 
    "_PlayerAvatar__doCmd", 
    "_PlayerAvatar__doSetForcedGuiControlMode", 
    "_PlayerAvatar__dumpVehicleState", 
    "_PlayerAvatar__dynamicObjectsCache", 
    "_PlayerAvatar__getAdditiveShotDispersionFactor", 
    "_PlayerAvatar__getBattleEventsAdditionalData", 
    "_PlayerAvatar__getDetailedVehicleDescriptor", 
    "_PlayerAvatar__getLeftTime", 
    "_PlayerAvatar__getRequestID", 
    "_PlayerAvatar__getSoundTypeForTracks", 
    "_PlayerAvatar__guiSetTargetInFocus", 
    "_PlayerAvatar__gunDamagedSound", 
    "_PlayerAvatar__initGUI", 
    "_PlayerAvatar__initGunRotator", 
    "_PlayerAvatar__isGuiCtrlModeMovingDisabled", 
    "_PlayerAvatar__isOwnBarrelUnderWater", 
    "_PlayerAvatar__isOwnVehicleSwitchingSiegeMode", 
    "_PlayerAvatar__makeScreenShot", 
    "_PlayerAvatar__onAction", 
    "_PlayerAvatar__onArenaPeriodChange", 
    "_PlayerAvatar__onArenaVehicleKilled", 
    "_PlayerAvatar__onInitStepCompleted", 
    "_PlayerAvatar__onSetOwnVehicleAuxPhysicsData", 
    "_PlayerAvatar__onSiegeStateUpdated", 
    "_PlayerAvatar__onStreamCompletePredef", 
    "_PlayerAvatar__onTimedOutCharge", 
    "_PlayerAvatar__onVehicleInfoAddedForStartVisual", 
    "_PlayerAvatar__onVehiclesListUpdatedForStartVisual", 
    "_PlayerAvatar__playOwnVehicleAutorotationSound", 
    "_PlayerAvatar__processVehicleAmmo", 
    "_PlayerAvatar__processVehicleEquipments", 
    "_PlayerAvatar__reloadGUI", 
    "_PlayerAvatar__reportClientStats", 
    "_PlayerAvatar__reportLag", 
    "_PlayerAvatar__setIsOnArena", 
    "_PlayerAvatar__showDamageIconAndPlaySound", 
    "_PlayerAvatar__showTimedOutShooting", 
    "_PlayerAvatar__startGUI", 
    "_PlayerAvatar__startVehicleVisual", 
    "_PlayerAvatar__startWaitingForCharge", 
    "_PlayerAvatar__startWaitingForShot", 
    "_PlayerAvatar__tryChargeCallback", 
    "_PlayerAvatar__tryShootCallback", 
    "_PlayerAvatar__updateConsumablesProcessors", 
    "_PlayerAvatar__updateCruiseControlPanel", 
    "_PlayerAvatar__updateVehicleSetting", 
    "_PlayerAvatar__updateVehicleStatus", 
    "_PlayerAvatar__verifyShooting", 
    "_PlayerAvatar__waitVehicleInfoForStartVisual", 
    "_chunk_destruction_lifecycle_v7", 
    "_doCmdInt", 
    "_doCmdInt2", 
    "_doCmdInt2Str", 
    "_doCmdInt3", 
    "_doCmdInt3Str", 
    "_doCmdInt4", 
    "_doCmdIntArr", 
    "_doCmdIntArrStrArr", 
    "_doCmdIntStr", 
    "_doCmdNoArgs", 
    "_doCmdStr", 
    "_doCmdStrArr", 
    "_mautorepair_original_on_enter_world", 
    "_mautorepair_original_on_leave_world", 
    "_mod_mring_xray50m_original_on_enter_world", 
    "_mod_mring_xray50m_original_on_leave_world", 
    "_mtvm_original_on_enter_world", 
    "_mtvm_original_on_leave_world", 
    "_update", 
    "_vegcam_original_enter", 
    "_vegcam_original_leave", 
    "activateGoodie", 
    "addBotToArena", 
    "addBotToArenaEx", 
    "addOrRemoveMarkerTo", 
    "aimingInfo", 
    "appLoader", 
    "autoAim", 
    "autoAimVehicle", 
    "banUnbanUser", 
    "battleEventsSummary", 
    "beforeSetupUpdate", 
    "bwProto", 
    "canMakeDualShot", 
    "cancelChargeCB", 
    "cancelShootingCB", 
    "cancelWaitingForShot", 
    "change_rank_xp", 
    "connectionMgr", 
    "consistentMatrices", 
    "controlAnotherVehicle", 
    "deviceStates", 
    "dropStopUntilFireMode", 
    "enableOwnVehicleAutorotation", 
    "enableServerAim", 
    "enemySPGHit", 
    "enemySPGShotSound", 
    "explodeProjectile", 
    "fireInVehicle", 
    "flGetAbilitiesProperties", 
    "followTeamID", 
    "getAttachedVehicleTurretMatrix", 
    "getForcedGuiControlModeFlags", 
    "getOwnVehicleHullAimingPitch", 
    "getOwnVehicleMatrix", 
    "getOwnVehiclePosition", 
    "getOwnVehicleShotDispersionAngle", 
    "getOwnVehicleSpeeds", 
    "getOwnVehicleStabilisedMatrix", 
    "getVehicleAttached", 
    "getVehicleDescriptor", 
    "guiSessionProvider", 
    "handleKey", 
    "handleKeyEvent", 
    "handleVehicleCollidedVehicle", 
    "hasBonusCap", 
    "hotReloadCGF", 
    "inCharge", 
    "initCompleted", 
    "initSpace", 
    "isDisableRespawnMode", 
    "isForcedGuiControlMode", 
    "isObserver", 
    "isOnArena", 
    "isOwnBarrelUnderWater", 
    "isPlayerInSquad", 
    "isSimulationSceneActive", 
    "isSynchronized", 
    "isVehicleAlive", 
    "isVehicleDrowning", 
    "isVehicleMoving", 
    "isVehicleOverturned", 
    "isVehiclesColorized", 
    "isWaitingForShot", 
    "killEngine", 
    "leaveArena", 
    "loadPrerequisites", 
    "lobbyContext", 
    "logBattleLoadingFinished", 
    "logXMPPEvents", 
    "magneticAutoAimTags", 
    "makeDefaultAvatarShotParams", 
    "makeDenunciation", 
    "makeVehicleMovementCommandByKeys", 
    "messenger_onActionByServer_chat2", 
    "modifyPlayerRelations", 
    "moveVehicle", 
    "moveVehicleByCurrentKeys", 
    "muteSounds", 
    "onAutoAimVehicleLost", 
    "onBattleEvents", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCmdResponse", 
    "onCmdResponseExt", 
    "onCollisionWithVehicle", 
    "onDynamicComponentCreated", 
    "onEnterWorld", 
    "onFrictionWithVehicle", 
    "onIGRTypeChanged", 
    "onKickedFromArena", 
    "onKickedFromServer", 
    "onLeaveWorld", 
    "onLockTarget", 
    "onLoginToCellFailed", 
    "onObservedByEnemy", 
    "onPrereqsLoaded", 
    "onRandomEvent", 
    "onRankUpdated", 
    "onRepairPointAction", 
    "onRoundFinished", 
    "onSightPointerEnemySpotted", 
    "onSightPointerInSectorChanged", 
    "onSightPointerVehicleDetected", 
    "onSpaceLoaded", 
    "onStreamComplete", 
    "onSwitchViewpoint", 
    "onTokenReceived", 
    "onUnitCallOk", 
    "onUnitError", 
    "onVehicleChanged", 
    "physicModeChanged", 
    "playSoundIfNotMuted", 
    "predictVehicleSetting", 
    "prerequisites", 
    "processInvitations", 
    "projectileMover", 
    "receiveAccountStats", 
    "receiveBattleResults", 
    "receiveEmptyBattleResults", 
    "receiveNotification", 
    "receivePhysicsDebugInfo", 
    "redrawVehicleOnRespawn", 
    "reload", 
    "reloadPlans", 
    "replenishAmmo", 
    "requestAccountStats", 
    "requestToken", 
    "resetVehicleAmmo", 
    "selectPlayer", 
    "setClientReady", 
    "setComponentsVisibility", 
    "setForcedGuiControlMode", 
    "setIsObserver", 
    "setPlayerReadyToBattle", 
    "setProjectilesPause", 
    "setUpdatedGoodiesSnapshot", 
    "setVehicleOverturned", 
    "set_isGunLocked", 
    "set_observableTeamID", 
    "set_ownVehicleAuxPhysicsData", 
    "set_ownVehicleGear", 
    "set_ownVehicleHullAimingPitchPacked", 
    "set_playerVehicleID", 
    "settingsCore", 
    "shoot", 
    "shootDualGun", 
    "showDevelopmentInfo", 
    "showOtherVehicleDamagedDevices", 
    "showOwnVehicleHitDirection", 
    "showShotResults", 
    "showTracer", 
    "showVehicleDamageInfo", 
    "showVehicleError", 
    "startResurrecting", 
    "startWaitingForShot", 
    "statsCollector", 
    "stopSetupSelection", 
    "stopTracer", 
    "storeClientCtx", 
    "syncVehicleAttrs", 
    "target", 
    "targetBlur", 
    "targetFocus", 
    "teleportVehicle", 
    "tuneupVehicle", 
    "tuneupVehiclePhysics", 
    "update", 
    "updateArena", 
    "updateAvatarPrivateStats", 
    "updateBurnoutUnavailable", 
    "updateBurnoutWarning", 
    "updateCarriedFlagPositions", 
    "updateDeathZoneWarningNotification

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "overridePresetID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__clearTimedOutShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction

- Kind: method
- Signature: (self, vehicleID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait

- Kind: method
- Signature: (self, vehicleID, callback, waitCallsLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "callback", 
      "waitCallsLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__destroyGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "doCmdMethod", 
      "cmd", 
      "callback"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4299, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode

- Kind: method
- Signature: (self, value, enableAiming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "enableAiming"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__dumpVehicleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getLeftTime

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "endTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks

- Kind: method
- Signature: (self, deviceName, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceName", 
      "extra"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus

- Kind: method
- Signature: (self, entity, isFocused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "isFocused"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__gunDamagedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__initGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__initGunRotator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__makeScreenShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fileType", 
      "fileMask"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "jpg", 
      "./../screenshots/"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "periodEndTime", 
      "periodLength", 
      "periodAdditionalInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "attackerID", 
      "equipmentID", 
      "reason", 
      "numVehiclesAffected"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onInitStepCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newState", 
      "timeToNextState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onTimedOutCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__processVehicleAmmo

- Kind: method
- Signature: (self, vehicleID, compactDescr, quantity, quantityInClip, _, __, ___)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "compactDescr", 
      "quantity", 
      "quantityInClip", 
      "_", 
      "__", 
      "___"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__processVehicleEquipments

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "compactDescr", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reloadGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reportClientStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reportLag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__setIsOnArena

- Kind: method
- Signature: (self, onArena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onArena"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "damageCode", 
      "extra", 
      "vehicleID", 
      "ignoreMessages"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__showTimedOutShooting

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotParams"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "resetControllers"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startWaitingForCharge

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startWaitingForShot

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotParams"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__tryChargeCallback

- Kind: method
- Signature: (self, chargeActionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chargeActionType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__tryShootCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateVehicleSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "code", 
      "value", 
      "fromServer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateVehicleStatus

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRepeat"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual

- Kind: method
- Signature: (self, vehicle, resetControllers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "resetControllers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt

- Kind: method
- Signature: (self, cmd, int1, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "s", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "int3", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "int3", 
      "s", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "int3", 
      "int4", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "arr", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "intArr", 
      "strArr", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "s", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmd", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "s", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "strArr", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._mautorepair_original_on_enter_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_destruction/mod_m_destruction_markers.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._mautorepair_original_on_leave_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_destruction/mod_m_destruction_markers.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._mod_mring_xray50m_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/tundra/mod_m_vegetation_cleaner2.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._mod_mring_xray50m_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/tundra/mod_m_vegetation_cleaner2.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._mtvm_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._mtvm_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._vegcam_original_enter

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_tank_visual_minimal/mod_m_tank_visual_minimal.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._vegcam_original_leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_tank_visual_minimal/mod_m_tank_visual_minimal.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.activateGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goodieID", 
      "callback"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.addBotToArena

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleTypeName", 
      "team", 
      "pos", 
      "group"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "0"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.addBotToArenaEx

- Kind: method
- Signature: (self, vehicleTypeName, team, *moduleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleTypeName", 
      "team"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3089, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.addOrRemoveMarkerTo

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.aimingInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.autoAim

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "target", 
      "magnetic"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.autoAimVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.banUnbanUser

- Kind: method
- Signature: (self, accountDBID, restrType, banPeriod, reason, isBan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "restrType", 
      "banPeriod", 
      "reason", 
      "isBan"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.battleEventsSummary

- Kind: method
- Signature: (self, summary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "summary"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.beforeSetupUpdate

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.canMakeDualShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.cancelChargeCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.cancelShootingCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.cancelWaitingForShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.change_rank_xp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.consistentMatrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.controlAnotherVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.deviceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.dropStopUntilFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.enableOwnVehicleAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "triggeredByKey"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.enableServerAim

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.enemySPGHit

- Kind: method
- Signature: (self, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.enemySPGShotSound

- Kind: method
- Signature: (self, shooterPosition, targetPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shooterPosition", 
      "targetPosition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.explodeProjectile

- Kind: method
- Signature: (self, shotID, effectsIndex, prefabEffIndex, effectMaterialIndex, shellTypeIdx, shellCaliber, endPoint, velocityDir, speed, damagedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "self", 
      "shotID", 
      "effectsIndex", 
      "prefabEffIndex", 
      "effectMaterialIndex", 
      "shellTypeIdx", 
      "shellCaliber", 
      "endPoint", 
      "velocityDir", 
      "speed", 
      "damagedDestructibles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.fireInVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.flGetAbilitiesProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.followTeamID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getAttachedVehicleTurretMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getForcedGuiControlModeFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleHullAimingPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehiclePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleShotDispersionAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "turretRotationSpeed", 
      "withShot"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleSpeeds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "getInstantaneous", 
      "isAttached"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getVehicleAttached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.handleVehicleCollidedVehicle

- Kind: method
- Signature: (self, vehA, vehB, hitPt, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehA", 
      "vehB", 
      "hitPt", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.hasBonusCap

- Kind: method
- Signature: (self, bonusCap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusCap"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.hotReloadCGF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.inCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.initCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.initSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isDisableRespawnMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isForcedGuiControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isOnArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isOwnBarrelUnderWater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isPlayerInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isSimulationSceneActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isSynchronized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleDrowning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleOverturned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehiclesColorized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isWaitingForShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.killEngine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.leaveArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.loadPrerequisites

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.logBattleLoadingFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intArr", 
      "strArr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.magneticAutoAimTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.makeDefaultAvatarShotParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "sourceID", 
      "gunIndexDelayed", 
      "shellKindIdx", 
      "predictShooting"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "Avatar", 
      "0", 
      "0", 
      "True"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "violatorID", 
      "topicID", 
      "violatorKind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.makeVehicleMovementCommandByKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "forceFlags", 
      "forceMask"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "204", 
      "0"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "reqID", 
      "args"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.modifyPlayerRelations

- Kind: method
- Signature: (self, targetVehicleID, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetVehicleID", 
      "actionID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.moveVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "isKeyDown", 
      "handbrakeFired"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.moveVehicleByCurrentKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isKeyDown", 
      "forceFlags", 
      "forceMask"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "204", 
      "0"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.muteSounds

- Kind: method
- Signature: (self, newMuteSounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newMuteSounds"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onAutoAimVehicleLost

- Kind: method
- Signature: (self, lossReasonFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lossReasonFlags"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onBattleEvents

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr", 
      "ext"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onCollisionWithVehicle

- Kind: method
- Signature: (self, point, energy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "point", 
      "energy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onFrictionWithVehicle

- Kind: method
- Signature: (self, otherID, frictionPoint, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "otherID", 
      "frictionPoint", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reasonCode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onLockTarget

- Kind: method
- Signature: (self, state, playVoiceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "playVoiceNotifications"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onLoginToCellFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onObservedByEnemy

- Kind: method
- Signature: (self, vehicleID, detectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "detectionType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onPrereqsLoaded

- Kind: method
- Signature: (self, resNames, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resNames", 
      "resourceRefs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onRandomEvent

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onRankUpdated

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newRank"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onRepairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onRoundFinished

- Kind: method
- Signature: (self, winnerTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "winnerTeam", 
      "reason"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerEnemySpotted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerInSectorChanged

- Kind: method
- Signature: (self, isScanning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isScanning"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerVehicleDetected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSpaceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "streamID", 
      "desc", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onUnitCallOk

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onUnitError

- Kind: method
- Signature: (self, requestID, curUnitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "requestID", 
      "curUnitMgrID", 
      "errorCode", 
      "errorString"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.physicModeChanged

- Kind: method
- Signature: (self, newMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.playSoundIfNotMuted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sound", 
      "checkFn"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.predictVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "code", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invitations"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.projectileMover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.receiveAccountStats

- Kind: method
- Signature: (self, requestID, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "stats"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.receiveBattleResults

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isSuccess", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.receiveEmptyBattleResults

- Kind: method
- Signature: (self, _isSuccess, _data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_isSuccess", 
      "_data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.receivePhysicsDebugInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.redrawVehicleOnRespawn

- Kind: method
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newVehCompactDescr", 
      "newVehOutfitCompactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.reloadPlans

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4390, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.replenishAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.requestAccountStats

- Kind: method
- Signature: (self, names, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "names", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.resetVehicleAmmo

- Kind: method
- Signature: (self, oldCompactDescr, newCompactDescr, quantity, stage, timeRemaining, totalTime, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "oldCompactDescr", 
      "newCompactDescr", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.selectPlayer

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setClientReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setComponentsVisibility

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setIsObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setPlayerReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setProjectilesPause

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPause"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setUpdatedGoodiesSnapshot

- Kind: method
- Signature: (self, updatedSnapshot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updatedSnapshot"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setVehicleOverturned

- Kind: method
- Signature: (self, isOverturned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOverturned"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_isGunLocked

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_observableTeamID

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleAuxPhysicsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleGear

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1321, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleHullAimingPitchPacked

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_playerVehicleID

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1279, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.shoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRepeat"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.shootDualGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chargeActionType", 
      "isPrepared", 
      "isRepeat"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showDevelopmentInfo

- Kind: method
- Signature: (self, code, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "arg"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showOtherVehicleDamagedDevices

- Kind: method
- Signature: (self, vehicleID, damagedExtras, destroyedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "damagedExtras", 
      "destroyedExtras"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showOwnVehicleHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, crits, isBlocked, isShellHE, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "crits", 
      "isBlocked", 
      "isShellHE", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showShotResults

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "results"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showTracer

- Kind: method
- Signature: (self, shooterID, shotID, isRicochet, effectsIndex, prefabEffIndex, shellTypeIdx, shellCaliber, refStartPoint, velocity, gravity, maxShotDist, gunIndex, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 14, 
    "argument_names": [
      "self", 
      "shooterID", 
      "shotID", 
      "isRicochet", 
      "effectsIndex", 
      "prefabEffIndex", 
      "shellTypeIdx", 
      "shellCaliber", 
      "refStartPoint", 
      "velocity", 
      "gravity", 
      "maxShotDist", 
      "gunIndex", 
      "gunInstallationIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "damageIndex", 
      "extraIndex", 
      "entityID", 
      "equipmentID", 
      "ignoreMessages"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "msgName", 
      "args"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.startResurrecting

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.startWaitingForShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shootingCooldown", 
      "predictShooting"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.stopSetupSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.stopTracer

- Kind: method
- Signature: (self, shotID, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shotID", 
      "endPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.storeClientCtx

- Kind: method
- Signature: (self, clientCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientCtx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.syncVehicleAttrs

- Kind: method
- Signature: (self, vehicleID, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "attrs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevEntity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.teleportVehicle

- Kind: method
- Signature: (self, position, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "yaw"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.tuneupVehicle

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jsonStr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.tuneupVehiclePhysics

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jsonStr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.update

- Kind: method
- Signature: (self, pickledDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pickledDiff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 4374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateArena

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateType", 
      "argStr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateBurnoutUnavailable

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateBurnoutWarning

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateCarriedFlagPositions

- Kind: method
- Signature: (self, flagIDs, positions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flagIDs", 
      "positions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDeathZoneWarningNotification

- Kind: method
- Signature: (self, enable, playerEntering, strikeTime, waveDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "enable", 
      "playerEntering", 
      "strikeTime", 
      "waveDuration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDestroyedDevicesIsRepairing

- Kind: method
- Signature: (self, vehicleID, extraIndex, progress, timeLeft, repairMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "extraIndex", 
      "progress", 
      "timeLeft", 
      "repairMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDrownLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "level", 
      "times"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDualGunState

- Kind: method
- Signature: (self, vehicleID, activeGun, gunStates, cooldownTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "activeGun", 
      "gunStates", 
      "cooldownTimes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDualGunStatus

- Kind: method
- Signature: (self, vehicleID, status, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "status", 
      "times"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateGunMarker

- Kind: method
- Signature: (self, vehicleID, shotPos, shotVec, dispersionAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "shotPos", 
      "shotVec", 
      "dispersionAngle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateMultiGunCollisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateOverturnLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "level", 
      "times"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updatePersonalDeathZoneWarningNotification

- Kind: method
- Signature: (self, visible, strikeDelay, launchTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "visible", 
      "strikeDelay", 
      "launchTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateQuestProgress

- Kind: method
- Signature: (self, questID, progressesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questID", 
      "progressesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateResourceAmount

- Kind: method
- Signature: (self, resourcePointID, newAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resourcePointID", 
      "newAmount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateSiegeStateStatus

- Kind: method
- Signature: (self, vehicleID, status, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "status", 
      "timeLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateTargetVehicleID

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateTargetingInfo

- Kind: method
- Signature: (self, entityId, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed, shotDispMultiplierFactor, gunShotDispersionFactorsTurretRotation, chassisShotDispersionFactorsMovement, chassisShotDispersionFactorsRotation, gunShotDispersionFactorsAfterShot, aimingTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 12, 
    "argument_names": [
      "self", 
      "entityId", 
      "turretYaw", 
      "gunPitch", 
      "maxTurretRotationSpeed", 
      "maxGunRotationSpeed", 
      "shotDispMultiplierFactor", 
      "gunShotDispersionFactorsTurretRotation", 
      "chassisShotDispersionFactorsMovement", 
      "chassisShotDispersionFactorsRotation", 
      "gunShotDispersionFactorsAfterShot", 
      "aimingTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleAmmo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "compactDescr", 
      "quantity", 
      "quantityInClipOrNextStage", 
      "previousStage", 
      "timeRemaining", 
      "totalTime", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleAmmoStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleClipReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "timeLeft", 
      "baseTime", 
      "firstTime", 
      "stunned", 
      "isBoostApplicable", 
      "clipTime"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleDeathZoneTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "time", 
      "zoneID", 
      "entered", 
      "finishTime", 
      "isCausingDamage", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "", 
      "False", 
      "critical"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleDestroyTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "period", 
      "warnLvl"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleGunReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "timeLeft", 
      "baseTime", 
      "clipTime"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, health, deathReasonID, isCrewActive, isRespawn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "health", 
      "deathReasonID", 
      "isCrewActive", 
      "isRespawn"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleOptionalDeviceStatus

- Kind: method
- Signature: (self, vehicleID, deviceID, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "deviceID", 
      "isOn"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, vehicleID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "code", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleSettings

- Kind: method
- Signature: (self, vehicleSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.userSeesWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.vehicle_onAppearanceReady

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.vehicle_onLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRepeat"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 2956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.waitForPlayerChoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Avatar.py", 
    "first_line": 3566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.REPAIR_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_auto_repair.WAIT_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_auto_repair._mautorepair_on_enter_world

- Kind: function
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair._mautorepair_on_leave_world

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_auto_repair/mod_m_auto_repair.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_auto_repair.auto_repair_mod

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_battle_active", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_last_repair_signature", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_extinguisher_keys", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_running", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_vehicle", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_callback_id", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_player", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_repair_keys", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._find_equipment_keys (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._fire_state (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._get_controller (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._get_damaged_modules (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._get_player_vehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._is_on_arena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._read_flag (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._scan_equipment (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._schedule (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._stop_monitoring (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._tick (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._try_extinguish (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._try_repair (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._use_equipment (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair.reset (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair.start (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair.stop (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.start (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__clearTimedOutShooting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__destroyGUI (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__doCmd (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__dumpVehicleState (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getLeftTime (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getRequestID (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__gunDamagedSound (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__initGUI (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__initGunRotator (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__makeScreenShot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onAction (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onArenaPeriodChange (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onInitStepCompleted (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onTimedOutCharge (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__processVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__processVehicleEquipments (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reloadGUI (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reportClientStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reportLag (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__setIsOnArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__showTimedOutShooting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startGUI (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startVehicleVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startWaitingForCharge (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startWaitingForShot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__tryChargeCallback (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__tryShootCallback (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateVehicleSetting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateVehicleStatus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__verifyShooting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt2 (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt2Str (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt3 (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt3Str (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt4 (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntArr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntArrStrArr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntStr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdNoArgs (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdStr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdStrArr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._mautorepair_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._mautorepair_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._mod_mring_xray50m_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._mod_mring_xray50m_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._mtvm_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._mtvm_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._update (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._vegcam_original_enter (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._vegcam_original_leave (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.activateGoodie (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.addBotToArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.addBotToArenaEx (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.addOrRemoveMarkerTo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.autoAim (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.banUnbanUser (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.battleEventsSummary (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.beforeSetupUpdate (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.cancelChargeCB (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.cancelShootingCB (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.cancelWaitingForShot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.change_rank_xp (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.controlAnotherVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.dropStopUntilFireMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.enableOwnVehicleAutorotation (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.enableServerAim (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.enemySPGHit (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.enemySPGShotSound (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.explodeProjectile (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.flGetAbilitiesProperties (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getAttachedVehicleTurretMatrix (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getForcedGuiControlModeFlags (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleHullAimingPitch (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleMatrix (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehiclePosition (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleShotDispersionAngle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleSpeeds (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleStabilisedMatrix (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getVehicleAttached (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getVehicleDescriptor (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.handleKey (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.handleKeyEvent (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.handleVehicleCollidedVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.hasBonusCap (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.hotReloadCGF (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.initSpace (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.isForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.isObserver (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.isPlayerInSquad (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.isSynchronized (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleMoving (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.isVehiclesColorized (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.killEngine (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.leaveArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.loadPrerequisites (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.logBattleLoadingFinished (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.logXMPPEvents (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.makeDefaultAvatarShotParams (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.makeDenunciation (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.makeVehicleMovementCommandByKeys (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.messenger_onActionByServer_chat2 (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.modifyPlayerRelations (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.moveVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.moveVehicleByCurrentKeys (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.muteSounds (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onAutoAimVehicleLost (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onBattleEvents (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onBecomeNonPlayer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onBecomePlayer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onCmdResponse (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onCmdResponseExt (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onCollisionWithVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onDynamicComponentCreated (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onEnterWorld (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onFrictionWithVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onIGRTypeChanged (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onKickedFromArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onKickedFromServer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onLeaveWorld (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onLockTarget (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onLoginToCellFailed (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onObservedByEnemy (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onPrereqsLoaded (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onRandomEvent (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onRankUpdated (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onRepairPointAction (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onRoundFinished (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerEnemySpotted (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerInSectorChanged (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerVehicleDetected (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onSpaceLoaded (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onStreamComplete (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onSwitchViewpoint (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onTokenReceived (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onUnitCallOk (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onUnitError (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onVehicleChanged (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.physicModeChanged (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.playSoundIfNotMuted (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.predictVehicleSetting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.prerequisites (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.processInvitations (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.projectileMover (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.receiveAccountStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.receiveBattleResults (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.receiveEmptyBattleResults (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.receiveNotification (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.receivePhysicsDebugInfo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.redrawVehicleOnRespawn (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.reload (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.reloadPlans (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.replenishAmmo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.requestAccountStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.requestToken (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.resetVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.selectPlayer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setClientReady (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setComponentsVisibility (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setIsObserver (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setPlayerReadyToBattle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setProjectilesPause (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setUpdatedGoodiesSnapshot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setVehicleOverturned (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.set_isGunLocked (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.set_observableTeamID (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleAuxPhysicsData (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleGear (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleHullAimingPitchPacked (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.set_playerVehicleID (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.shoot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.shootDualGun (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showDevelopmentInfo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showOtherVehicleDamagedDevices (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showOwnVehicleHitDirection (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showShotResults (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showTracer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showVehicleDamageInfo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showVehicleError (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.startResurrecting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.startWaitingForShot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.stopSetupSelection (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.stopTracer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.storeClientCtx (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.syncVehicleAttrs (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.targetBlur (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.targetFocus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.teleportVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.tuneupVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.tuneupVehiclePhysics (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.update (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateAvatarPrivateStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateBurnoutUnavailable (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateBurnoutWarning (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateCarriedFlagPositions (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateDeathZoneWarningNotification (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateDestroyedDevicesIsRepairing (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateDrownLevel (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateDualGunState (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateDualGunStatus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateGunMarker (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateMultiGunCollisions (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateOverturnLevel (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updatePersonalDeathZoneWarningNotification (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateQuestProgress (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateResourceAmount (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateSiegeStateStatus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateTargetVehicleID (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateTargetingInfo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleAmmoStates (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleClipReloadTime (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleDeathZoneTimer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleDestroyTimer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleGunReloadTime (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleHealth (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleOptionalDeviceStatus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleSetting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleSettings (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.userSeesWorld (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.vehicle_onAppearanceReady (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.vehicle_onLeaveWorld (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.verifyShooting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.waitForPlayerChoice (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.aimingInfo (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.autoAimVehicle (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.canMakeDualShot (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.consistentMatrices (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.deviceStates (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.fireInVehicle (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.followTeamID (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.inCharge (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.initCompleted (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isDisableRespawnMode (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isOnArena (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isOwnBarrelUnderWater (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isSimulationSceneActive (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleAlive (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleDrowning (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleOverturned (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isWaitingForShot (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.magneticAutoAimTags (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.target (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.vehicles (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → BigWorld.Entity (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → ClientChat.ClientChat (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.AvatarObserver.AvatarObserver (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.CombatEquipmentManager.CombatEquipmentManager (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.avatar_epic_data.AvatarEpicData (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.triggers_controller.TriggersController (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.vehicle_removal_controller.VehicleRemovalController (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.visual_script_controller.VisualScriptController (Runtime class __bases__)
- gui.mods.mod_m_auto_repair — EXPOSES_RUNTIME_INSTANCE → gui.mods.mod_m_auto_repair.AutoTrackRepair (Instance found in module global namespace)
- gui.mods.mod_m_auto_repair — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.mods.mod_m_auto_repair — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:55Z | runtime_introspection | Read-only REPL inventory: 336 symbols and 343 relationships.
