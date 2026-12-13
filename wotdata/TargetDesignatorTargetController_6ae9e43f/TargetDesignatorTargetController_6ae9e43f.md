# TargetDesignatorTargetController runtime API

- Module: TargetDesignatorTargetController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:51Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### TargetDesignatorTargetController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "DIRECT_DETECTION_TYPE", 
    "EVENT_BUS_SCOPE", 
    "FEEDBACK_EVENT_ID", 
    "IBattleSessionProvider", 
    "TargetDesignatorTargetController", 
    "VEHICLE_VIEW_STATE", 
    "VehicleDynamicComponent", 
    "absolute_import", 
    "descriptor", 
    "events", 
    "g_eventBus", 
    "g_playerEvents", 
    "getVehicleIDAttached", 
    "isFPV", 
    "partial", 
    "typing"
  ]
}

### TargetDesignatorTargetController.DIRECT_DETECTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FORCED", 
    "ILLUMINATION_FLARE", 
    "RAYTRACE", 
    "RECON", 
    "SIGHT_POINTER_DETECTION", 
    "SIGHT_POINTER_IN_SECTOR", 
    "SPECIAL_RECON", 
    "SPECIAL_SIXTH_SENSE_TYPES", 
    "STEALTH_RADAR", 
    "UNSPOTTED"
  ], 
  "bases": []
}

### TargetDesignatorTargetController.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### TargetDesignatorTargetController.FEEDBACK_EVENT_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 88, 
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

### TargetDesignatorTargetController.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### TargetDesignatorTargetController.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.IBattleSessionProvider"
}

### TargetDesignatorTargetController.TargetDesignatorTargetController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_TargetDesignatorTargetController__onMarkersManagerMarkersCreated", 
    "_TargetDesignatorTargetController__onVehicleControlling", 
    "_TargetDesignatorTargetController__update", 
    "_onComponentAppearanceUpdate", 
    "onDestroy", 
    "session", 
    "set_hasUnspottedIndicator", 
    "set_spottedMarker"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent"
  ]
}

### TargetDesignatorTargetController.TargetDesignatorTargetController._TargetDesignatorTargetController__onMarkersManagerMarkersCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.TargetDesignatorTargetController"
}

### TargetDesignatorTargetController.TargetDesignatorTargetController._TargetDesignatorTargetController__onVehicleControlling

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.TargetDesignatorTargetController"
}

### TargetDesignatorTargetController.TargetDesignatorTargetController._TargetDesignatorTargetController__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.TargetDesignatorTargetController"
}

### TargetDesignatorTargetController.TargetDesignatorTargetController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.TargetDesignatorTargetController"
}

### TargetDesignatorTargetController.TargetDesignatorTargetController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.TargetDesignatorTargetController"
}

### TargetDesignatorTargetController.TargetDesignatorTargetController.set_hasUnspottedIndicator

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.TargetDesignatorTargetController"
}

### TargetDesignatorTargetController.TargetDesignatorTargetController.set_spottedMarker

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.TargetDesignatorTargetController"
}

### TargetDesignatorTargetController.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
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

### TargetDesignatorTargetController.VehicleDynamicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

### TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTargetController.VehicleDynamicComponent"
}

### TargetDesignatorTargetController.descriptor

- Kind: function
- Signature: (class_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### TargetDesignatorTargetController.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### TargetDesignatorTargetController.getVehicleIDAttached

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### TargetDesignatorTargetController.isFPV

- Kind: function
- Signature: (vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### TargetDesignatorTargetController.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- TargetDesignatorTargetController.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- TargetDesignatorTargetController.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.exit (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.getCtx (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.start (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.stop (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTargetController.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTargetController.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTargetController.IBattleSessionProvider.battleCache (Runtime property descriptor)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTargetController.IBattleSessionProvider.dynamic (Runtime property descriptor)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTargetController.IBattleSessionProvider.invitations (Runtime property descriptor)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTargetController.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- TargetDesignatorTargetController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTargetController.IBattleSessionProvider.shared (Runtime property descriptor)
- TargetDesignatorTargetController.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- TargetDesignatorTargetController.TargetDesignatorTargetController — DECLARES_METHOD → TargetDesignatorTargetController.TargetDesignatorTargetController._TargetDesignatorTargetController__onMarkersManagerMarkersCreated (Runtime class dictionary)
- TargetDesignatorTargetController.TargetDesignatorTargetController — DECLARES_METHOD → TargetDesignatorTargetController.TargetDesignatorTargetController._TargetDesignatorTargetController__onVehicleControlling (Runtime class dictionary)
- TargetDesignatorTargetController.TargetDesignatorTargetController — DECLARES_METHOD → TargetDesignatorTargetController.TargetDesignatorTargetController._TargetDesignatorTargetController__update (Runtime class dictionary)
- TargetDesignatorTargetController.TargetDesignatorTargetController — DECLARES_METHOD → TargetDesignatorTargetController.TargetDesignatorTargetController._onComponentAppearanceUpdate (Runtime class dictionary)
- TargetDesignatorTargetController.TargetDesignatorTargetController — DECLARES_METHOD → TargetDesignatorTargetController.TargetDesignatorTargetController.onDestroy (Runtime class dictionary)
- TargetDesignatorTargetController.TargetDesignatorTargetController — DECLARES_METHOD → TargetDesignatorTargetController.TargetDesignatorTargetController.set_hasUnspottedIndicator (Runtime class dictionary)
- TargetDesignatorTargetController.TargetDesignatorTargetController — DECLARES_METHOD → TargetDesignatorTargetController.TargetDesignatorTargetController.set_spottedMarker (Runtime class dictionary)
- TargetDesignatorTargetController.TargetDesignatorTargetController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- TargetDesignatorTargetController.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_METHOD → TargetDesignatorTargetController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- TargetDesignatorTargetController.VehicleDynamicComponent — DECLARES_PROPERTY → TargetDesignatorTargetController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- TargetDesignatorTargetController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TargetDesignatorTargetController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- TargetDesignatorTargetController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- TargetDesignatorTargetController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- TargetDesignatorTargetController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- TargetDesignatorTargetController.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- TargetDesignatorTargetController — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- TargetDesignatorTargetController — IMPORTS → gui.shared.events (Runtime module namespace reference)
- TargetDesignatorTargetController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:51Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 83 relationships.
