# IlluminationFlareTargetController runtime API

- Module: IlluminationFlareTargetController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:36Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### IlluminationFlareTargetController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "FEEDBACK_EVENT_ID", 
    "IBattleSessionProvider", 
    "IlluminationFlareTargetController", 
    "LOG_CURRENT_EXCEPTION", 
    "VEHICLE_VIEW_STATE", 
    "VehicleDynamicComponent", 
    "absolute_import", 
    "descriptor", 
    "events", 
    "g_eventBus"
  ]
}

### IlluminationFlareTargetController.EVENT_BUS_SCOPE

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

### IlluminationFlareTargetController.FEEDBACK_EVENT_ID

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

### IlluminationFlareTargetController.IBattleSessionProvider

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

### IlluminationFlareTargetController.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

### IlluminationFlareTargetController.IlluminationFlareTargetController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_IlluminationFlareTargetController__onMarkersManagerMarkersCreated", 
    "_IlluminationFlareTargetController__onVehicleControlling", 
    "_IlluminationFlareTargetController__update", 
    "onDestroy", 
    "session", 
    "set_spottedMarker"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent"
  ]
}

### IlluminationFlareTargetController.IlluminationFlareTargetController._IlluminationFlareTargetController__onMarkersManagerMarkersCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IlluminationFlareTargetController"
}

### IlluminationFlareTargetController.IlluminationFlareTargetController._IlluminationFlareTargetController__onVehicleControlling

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IlluminationFlareTargetController"
}

### IlluminationFlareTargetController.IlluminationFlareTargetController._IlluminationFlareTargetController__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IlluminationFlareTargetController"
}

### IlluminationFlareTargetController.IlluminationFlareTargetController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IlluminationFlareTargetController"
}

### IlluminationFlareTargetController.IlluminationFlareTargetController.set_spottedMarker

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.IlluminationFlareTargetController"
}

### IlluminationFlareTargetController.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### IlluminationFlareTargetController.VEHICLE_VIEW_STATE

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

### IlluminationFlareTargetController.VehicleDynamicComponent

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

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.descriptor

- Kind: function
- Signature: (class_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- IlluminationFlareTargetController.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- IlluminationFlareTargetController.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.exit (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.getCtx (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.start (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.stop (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_METHOD → IlluminationFlareTargetController.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_PROPERTY → IlluminationFlareTargetController.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_PROPERTY → IlluminationFlareTargetController.IBattleSessionProvider.battleCache (Runtime property descriptor)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_PROPERTY → IlluminationFlareTargetController.IBattleSessionProvider.dynamic (Runtime property descriptor)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_PROPERTY → IlluminationFlareTargetController.IBattleSessionProvider.invitations (Runtime property descriptor)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_PROPERTY → IlluminationFlareTargetController.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- IlluminationFlareTargetController.IBattleSessionProvider — DECLARES_PROPERTY → IlluminationFlareTargetController.IBattleSessionProvider.shared (Runtime property descriptor)
- IlluminationFlareTargetController.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- IlluminationFlareTargetController.IlluminationFlareTargetController — DECLARES_METHOD → IlluminationFlareTargetController.IlluminationFlareTargetController._IlluminationFlareTargetController__onMarkersManagerMarkersCreated (Runtime class dictionary)
- IlluminationFlareTargetController.IlluminationFlareTargetController — DECLARES_METHOD → IlluminationFlareTargetController.IlluminationFlareTargetController._IlluminationFlareTargetController__onVehicleControlling (Runtime class dictionary)
- IlluminationFlareTargetController.IlluminationFlareTargetController — DECLARES_METHOD → IlluminationFlareTargetController.IlluminationFlareTargetController._IlluminationFlareTargetController__update (Runtime class dictionary)
- IlluminationFlareTargetController.IlluminationFlareTargetController — DECLARES_METHOD → IlluminationFlareTargetController.IlluminationFlareTargetController.onDestroy (Runtime class dictionary)
- IlluminationFlareTargetController.IlluminationFlareTargetController — DECLARES_METHOD → IlluminationFlareTargetController.IlluminationFlareTargetController.set_spottedMarker (Runtime class dictionary)
- IlluminationFlareTargetController.IlluminationFlareTargetController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- IlluminationFlareTargetController.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_METHOD → IlluminationFlareTargetController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent — DECLARES_PROPERTY → IlluminationFlareTargetController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- IlluminationFlareTargetController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- IlluminationFlareTargetController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- IlluminationFlareTargetController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- IlluminationFlareTargetController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- IlluminationFlareTargetController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- IlluminationFlareTargetController — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:36Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 78 relationships.
