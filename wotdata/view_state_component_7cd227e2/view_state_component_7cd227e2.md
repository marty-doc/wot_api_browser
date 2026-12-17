# view_state_component runtime API

- Module: view_state_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:57Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### view_state_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BuffDisplayedState", 
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "FEEDBACK_EVENT_ID", 
    "IBattleSessionProvider", 
    "MarkersManagerEvent", 
    "VEHICLE_VIEW_STATE", 
    "ViewStateComponent", 
    "ViewStateComponentAdaptor", 
    "ViewStateUpdater", 
    "_AggressiveDetectionStateUpdater", 
    "_AllySupportStateUpdater", 
    "_AoeHealStateUpdater", 
    "_AoeInspireStateUpdater", 
    "_BerserkStateUpdater", 
    "_ConcentrationStateUpdater", 
    "_FastRechargeStateUpdater", 
    "_HunterStateUpdater", 
    "_JuggernautStateUpdater", 
    "_MarchStateUpdater", 
    "_RiskyAttackBuffStateUpdater", 
    "_RiskyAttackHealStateUpdater", 
    "_SniperStateUpdater", 
    "_SureShotStateUpdater", 
    "_VIEW_STATE_UPDATERS", 
    "_viewStateUpdaterFactory", 
    "absolute_import", 
    "cached_property", 
    "dependency", 
    "g_eventBus", 
    "getTimeInterval", 
    "typing", 
    "weakref"
  ]
}

### view_state_component.BuffDisplayedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "BERSERK", 
    "CONCENTRATION", 
    "EMPTY", 
    "FAST_RECHARGE", 
    "HUNTER", 
    "JUGGERNAUT", 
    "MARCH", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SNIPER", 
    "SURE_SHOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### view_state_component.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### view_state_component.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.DynamicScriptComponent"
}

### view_state_component.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.DynamicScriptComponent"
}

### view_state_component.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.DynamicScriptComponent"
}

### view_state_component.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.DynamicScriptComponent"
}

### view_state_component.EVENT_BUS_SCOPE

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

### view_state_component.FEEDBACK_EVENT_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### view_state_component.IBattleSessionProvider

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

### view_state_component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.IBattleSessionProvider"
}

### view_state_component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.IBattleSessionProvider"
}

### view_state_component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.IBattleSessionProvider"
}

### view_state_component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.IBattleSessionProvider"
}

### view_state_component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.IBattleSessionProvider"
}

### view_state_component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.IBattleSessionProvider"
}

### view_state_component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.IBattleSessionProvider", 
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

### view_state_component.MarkersManagerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MARKERS_CREATED", 
    "getMarkersManager"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### view_state_component.MarkersManagerEvent.getMarkersManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.MarkersManagerEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/events.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### view_state_component.ViewStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_invalidateViewState", 
    "_onAvatarReady", 
    "onDestroy", 
    "set_isActive", 
    "set_timeInterval"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### view_state_component.ViewStateComponent._invalidateViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.ViewStateComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.ViewStateComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.ViewStateComponent.set_isActive

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.ViewStateComponent.set_timeInterval

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.ViewStateComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ViewStateComponentAdaptor__invalidateViewState", 
    "destroy", 
    "entity", 
    "isActive", 
    "isSourceVehicle", 
    "timeInterval", 
    "updateState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### view_state_component.ViewStateComponentAdaptor._ViewStateComponentAdaptor__invalidateViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.ViewStateComponentAdaptor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.ViewStateComponentAdaptor.entity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.ViewStateComponentAdaptor"
}

### view_state_component.ViewStateComponentAdaptor.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.ViewStateComponentAdaptor"
}

### view_state_component.ViewStateComponentAdaptor.isSourceVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.ViewStateComponentAdaptor"
}

### view_state_component.ViewStateComponentAdaptor.timeInterval

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.ViewStateComponentAdaptor"
}

### view_state_component.ViewStateComponentAdaptor.updateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.ViewStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE", 
    "_controllingVehicleID", 
    "_getState", 
    "_invalidateState", 
    "_sessionProvider", 
    "_vehicleStateCtrl", 
    "destroy", 
    "invalidate", 
    "onVehicleControlling"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### view_state_component.ViewStateUpdater._controllingVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.ViewStateUpdater"
}

### view_state_component.ViewStateUpdater._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.ViewStateUpdater._invalidateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.ViewStateUpdater.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.ViewStateUpdater.invalidate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.ViewStateUpdater.onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component.ViewStateUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component._AggressiveDetectionStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._AllySupportStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._AoeHealStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE", 
    "_getState"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._AoeHealStateUpdater._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component._AoeHealStateUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component._AoeInspireStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE", 
    "_getState"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._AoeInspireStateUpdater._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "view_state_component._AoeInspireStateUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component._BerserkStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._ConcentrationStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._FastRechargeStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._HunterStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._JuggernautStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._MarchStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._RiskyAttackBuffStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._RiskyAttackHealStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._SniperStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._SureShotStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

### view_state_component._viewStateUpdaterFactory

- Kind: function
- Signature: (stateID, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "stateID", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/view_state_component.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### view_state_component.cached_property

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### view_state_component.getTimeInterval

- Kind: function
- Signature: (fixedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fixedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/fixed_dict.py", 
    "first_line": 47, 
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

- view_state_component.BuffDisplayedState — INHERITS → enum.IntEnum (Runtime class __bases__)
- view_state_component.DynamicScriptComponent — DECLARES_METHOD → view_state_component.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- view_state_component.DynamicScriptComponent — DECLARES_METHOD → view_state_component.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- view_state_component.DynamicScriptComponent — DECLARES_METHOD → view_state_component.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- view_state_component.DynamicScriptComponent — DECLARES_METHOD → view_state_component.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- view_state_component.DynamicScriptComponent — DECLARES_PROPERTY → view_state_component.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- view_state_component.DynamicScriptComponent — DECLARES_PROPERTY → view_state_component.DynamicScriptComponent._isValid (Runtime property descriptor)
- view_state_component.DynamicScriptComponent — DECLARES_PROPERTY → view_state_component.DynamicScriptComponent.keyName (Runtime property descriptor)
- view_state_component.DynamicScriptComponent — DECLARES_PROPERTY → view_state_component.DynamicScriptComponent.spaceID (Runtime property descriptor)
- view_state_component.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- view_state_component.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- view_state_component.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.exit (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.start (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.stop (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_METHOD → view_state_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- view_state_component.IBattleSessionProvider — DECLARES_PROPERTY → view_state_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- view_state_component.IBattleSessionProvider — DECLARES_PROPERTY → view_state_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- view_state_component.IBattleSessionProvider — DECLARES_PROPERTY → view_state_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- view_state_component.IBattleSessionProvider — DECLARES_PROPERTY → view_state_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- view_state_component.IBattleSessionProvider — DECLARES_PROPERTY → view_state_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- view_state_component.IBattleSessionProvider — DECLARES_PROPERTY → view_state_component.IBattleSessionProvider.shared (Runtime property descriptor)
- view_state_component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- view_state_component.MarkersManagerEvent — DECLARES_METHOD → view_state_component.MarkersManagerEvent.getMarkersManager (Runtime class dictionary)
- view_state_component.MarkersManagerEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- view_state_component.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- view_state_component.ViewStateComponentAdaptor — DECLARES_METHOD → view_state_component.ViewStateComponentAdaptor._ViewStateComponentAdaptor__invalidateViewState (Runtime class dictionary)
- view_state_component.ViewStateComponentAdaptor — DECLARES_METHOD → view_state_component.ViewStateComponentAdaptor.destroy (Runtime class dictionary)
- view_state_component.ViewStateComponentAdaptor — DECLARES_METHOD → view_state_component.ViewStateComponentAdaptor.updateState (Runtime class dictionary)
- view_state_component.ViewStateComponentAdaptor — DECLARES_PROPERTY → view_state_component.ViewStateComponentAdaptor.entity (Runtime property descriptor)
- view_state_component.ViewStateComponentAdaptor — DECLARES_PROPERTY → view_state_component.ViewStateComponentAdaptor.isActive (Runtime property descriptor)
- view_state_component.ViewStateComponentAdaptor — DECLARES_PROPERTY → view_state_component.ViewStateComponentAdaptor.isSourceVehicle (Runtime property descriptor)
- view_state_component.ViewStateComponentAdaptor — DECLARES_PROPERTY → view_state_component.ViewStateComponentAdaptor.timeInterval (Runtime property descriptor)
- view_state_component.ViewStateComponentAdaptor — INHERITS → __builtin__.object (Runtime class __bases__)
- view_state_component.ViewStateComponent — DECLARES_METHOD → view_state_component.ViewStateComponent._invalidateViewState (Runtime class dictionary)
- view_state_component.ViewStateComponent — DECLARES_METHOD → view_state_component.ViewStateComponent._onAvatarReady (Runtime class dictionary)
- view_state_component.ViewStateComponent — DECLARES_METHOD → view_state_component.ViewStateComponent.onDestroy (Runtime class dictionary)
- view_state_component.ViewStateComponent — DECLARES_METHOD → view_state_component.ViewStateComponent.set_isActive (Runtime class dictionary)
- view_state_component.ViewStateComponent — DECLARES_METHOD → view_state_component.ViewStateComponent.set_timeInterval (Runtime class dictionary)
- view_state_component.ViewStateComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- view_state_component.ViewStateUpdater — DECLARES_METHOD → view_state_component.ViewStateUpdater._getState (Runtime class dictionary)
- view_state_component.ViewStateUpdater — DECLARES_METHOD → view_state_component.ViewStateUpdater._invalidateState (Runtime class dictionary)
- view_state_component.ViewStateUpdater — DECLARES_METHOD → view_state_component.ViewStateUpdater.destroy (Runtime class dictionary)
- view_state_component.ViewStateUpdater — DECLARES_METHOD → view_state_component.ViewStateUpdater.invalidate (Runtime class dictionary)
- view_state_component.ViewStateUpdater — DECLARES_METHOD → view_state_component.ViewStateUpdater.onVehicleControlling (Runtime class dictionary)
- view_state_component.ViewStateUpdater — DECLARES_PROPERTY → view_state_component.ViewStateUpdater._controllingVehicleID (Runtime property descriptor)
- view_state_component.ViewStateUpdater — INHERITS → __builtin__.object (Runtime class __bases__)
- view_state_component._AggressiveDetectionStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._AllySupportStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._AoeHealStateUpdater — DECLARES_METHOD → view_state_component._AoeHealStateUpdater._getState (Runtime class dictionary)
- view_state_component._AoeHealStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._AoeInspireStateUpdater — DECLARES_METHOD → view_state_component._AoeInspireStateUpdater._getState (Runtime class dictionary)
- view_state_component._AoeInspireStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._BerserkStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._ConcentrationStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._FastRechargeStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._HunterStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._JuggernautStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._MarchStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._RiskyAttackBuffStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._RiskyAttackHealStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._SniperStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._SureShotStateUpdater — INHERITS → view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component.cached_property — INHERITS → __builtin__.object (Runtime class __bases__)
- view_state_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- view_state_component — IMPORTS → typing (Runtime module namespace reference)
- view_state_component — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:57Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 92 relationships.
