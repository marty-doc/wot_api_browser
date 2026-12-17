# comp7_core.arena_components.comp7_core_equipment_component runtime API

- Module: comp7_core.arena_components.comp7_core_equipment_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:23Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### comp7_core.arena_components.comp7_core_equipment_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ClientArenaComponent", 
    "Comp7CoreEquipmentComponent", 
    "FEEDBACK_EVENT_ID", 
    "GenericComponents", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "List", 
    "Math", 
    "_AoeHealEffect", 
    "_Effect", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "defaultdict", 
    "dependency", 
    "logging", 
    "math_utils", 
    "typing", 
    "viewvalues"
  ]
}

### comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateType", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_AOE_HEAL_EFFECT", 
    "_Comp7CoreEquipmentComponent__clear", 
    "_Comp7CoreEquipmentComponent__onVehicleFeedbackReceived", 
    "_Comp7CoreEquipmentComponent__sessionProvider", 
    "_Comp7CoreEquipmentComponent__updateAoeEffect", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect

- Kind: method
- Signature: (self, eventID, vehicleID, value, effectClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value", 
      "effectClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.FEEDBACK_EVENT_ID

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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 3, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider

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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider"
}

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider", 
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

### comp7_core.arena_components.comp7_core_equipment_component.List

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

### comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getPath", 
    "_updateRadius"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component._Effect"
  ]
}

### comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect._getPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect._updateRadius

- Kind: method
- Signature: (self, root, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "root", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_Effect__sessionProvider", 
    "_dynObjectsCache", 
    "_getDynObjectsCacheConfig", 
    "_getParent", 
    "_getPath", 
    "_getPosition", 
    "_load", 
    "_modeController", 
    "_onLoaded", 
    "_updateRadius", 
    "destroy", 
    "isVisible", 
    "radius", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect._getDynObjectsCacheConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect._getParent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect._getPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect._getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect._load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect._onLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect._updateRadius

- Kind: method
- Signature: (self, root, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "root", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect.isVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "value", 
      "checkTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect.radius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect"
}

### comp7_core.arena_components.comp7_core_equipment_component._Effect.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.arena_components.comp7_core_equipment_component._Effect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.arena_components.comp7_core_equipment_component._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7_core.arena_components.comp7_core_equipment_component.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### comp7_core.arena_components.comp7_core_equipment_component.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.destroy (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent.update (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__clear (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent.activate (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent.deactivate (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.List — INHERITS → __builtin__.list (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect._getPath (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect._updateRadius (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect — INHERITS → comp7_core.arena_components.comp7_core_equipment_component._Effect (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component._Effect._getDynObjectsCacheConfig (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component._Effect._getParent (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component._Effect._getPath (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component._Effect._getPosition (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component._Effect._load (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component._Effect._onLoaded (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component._Effect._updateRadius (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component._Effect.destroy (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component._Effect.isVisible (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — DECLARES_METHOD → comp7_core.arena_components.comp7_core_equipment_component._Effect.start (Runtime class dictionary)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — DECLARES_PROPERTY → comp7_core.arena_components.comp7_core_equipment_component._Effect._modeController (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — DECLARES_PROPERTY → comp7_core.arena_components.comp7_core_equipment_component._Effect.radius (Runtime property descriptor)
- comp7_core.arena_components.comp7_core_equipment_component._Effect — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- comp7_core.arena_components.comp7_core_equipment_component — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.arena_components.comp7_core_equipment_component — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component — IMPORTS → CGF (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component — IMPORTS → GenericComponents (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component — IMPORTS → Math (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component — IMPORTS → logging (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component — IMPORTS → math_utils (Runtime module namespace reference)
- comp7_core.arena_components.comp7_core_equipment_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:23Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 83 relationships.
