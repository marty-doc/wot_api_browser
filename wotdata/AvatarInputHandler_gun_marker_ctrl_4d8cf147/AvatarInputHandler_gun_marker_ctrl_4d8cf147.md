# AvatarInputHandler.gun_marker_ctrl runtime API

- Module: AvatarInputHandler.gun_marker_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:38Z
- Symbols: 385
- Resources: 0

## Runtime symbols

### AvatarInputHandler.gun_marker_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 72, 
  "attribute_names": [
    "AimingSystems", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "DestructibleEntity", 
    "EVENT_BUS_SCOPE", 
    "GUI", 
    "GunMarkerEvent", 
    "GunMarkerState", 
    "IBattleSessionProvider", 
    "IGunMarkerController", 
    "ISettingsCore", 
    "MODERN_HE_DAMAGE_ABSORPTION_FACTOR", 
    "MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_SHIELDS", 
    "Math", 
    "VEHICLE_TRACE_BACKWARD_LENGTH", 
    "VEHICLE_TRACE_FORWARD_LENGTH", 
    "VehicleEntity", 
    "_ArcadeArtilleryHitMarkerController", 
    "_ArtyHitMarkerController", 
    "_BASE_PIERCING_PERCENT", 
    "_BINDING_ID", 
    "_CrosshairShotResults", 
    "_DebugGunMarkersDecorator", 
    "_DefaultGunMarkerController", 
    "_DualAccMarkerController", 
    "_ENABLED_MAX_PROJECTION_CHECK", 
    "_EmptyGunMarkerController", 
    "_GunMarkerController", 
    "_GunMarkersDPFactory", 
    "_GunMarkersDecorator", 
    "_IS_EXTENDED_GUN_MARKER_ENABLED", 
    "_MARKER_FLAG", 
    "_MARKER_TYPE", 
    "_MAX_PROJECTION_ANGLE", 
    "_MAX_PROJECTION_ANGLE_COS", 
    "_SHOT_RESULT", 
    "_SPGGunMarkerController", 
    "_StandardShotResult", 
    "_USE_DEBUG_MARKERS_DECORATOR", 
    "_calcScale", 
    "_computePiercingPowerRandomizationImpl", 
    "_logger", 
    "_makeWorldMatrix", 
    "_setupGunMarkerSizeLimits", 
    "absolute_import", 
    "aih_constants", 
    "aih_global_binding", 
    "almostZero", 
    "computePiercingPowerAtDist", 
    "constants", 
    "createArcadeArtilleryHit", 
    "createArtyHit", 
    "createGunMarker", 
    "createShotResultResolver", 
    "dependency", 
    "division", 
    "g_eventBus", 
    "logging", 
    "math", 
    "namedtuple", 
    "round_py2_style", 
    "typing", 
    "useClientGunMarker", 
    "useDefaultGunMarkers", 
    "useServerGunMarker"
  ]
}

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.CallbackDelayer"
}

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.CallbackDelayer"
}

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.CallbackDelayer"
}

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.CallbackDelayer"
}

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.CallbackDelayer"
}

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.CallbackDelayer"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_DestructibleEntity__checkStateTriggers", 
    "_DestructibleEntity__setDamageStickers", 
    "_DestructibleEntity__setDamageStickersDelayed", 
    "_DestructibleEntity__setPickingEnabled", 
    "_DestructibleEntity__updateState", 
    "collideSegmentExt", 
    "drawEdge", 
    "getGuiNode", 
    "getMatinfo", 
    "getStateBounds", 
    "isAlive", 
    "isDestroyed", 
    "isDestructibleComponent", 
    "isPlayerTeam", 
    "onEnterWorld", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "prerequisites", 
    "removeEdge", 
    "set_damageStickers", 
    "set_health", 
    "set_isActive", 
    "showDamageFromExplosion", 
    "showDamageFromShot"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__checkStateTriggers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__setDamageStickersDelayed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__setPickingEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__updateState

- Kind: method
- Signature: (self, stateName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.getGuiNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.getStateBounds

- Kind: method
- Signature: (self, stateName, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isDestructibleComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.onHealthChanged

- Kind: method
- Signature: (self, newHealth, attackerID, attackReasonID, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.set_health

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.set_isActive

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, damage, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitEffectCode, damage, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.EVENT_BUS_SCOPE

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

### AvatarInputHandler.gun_marker_ctrl.GunMarkerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "UPDATE_PIERCING_DATA", 
    "UPDATE_TRACKED_GUN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### AvatarInputHandler.gun_marker_ctrl.GunMarkerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromGunMarkerInfo"
  ], 
  "bases": [
    "aih_constants.GunMarkerState"
  ]
}

### AvatarInputHandler.gun_marker_ctrl.GunMarkerState.fromGunMarkerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.GunMarkerState"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider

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

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getPosition", 
    "getSizes", 
    "onRecreateDevice", 
    "reset", 
    "setFlag", 
    "setPosition", 
    "setSizes", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.getSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.setFlag

- Kind: method
- Signature: (self, positive, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.setPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.setSizes

- Kind: method
- Signature: (self, newSizes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.update

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

### AvatarInputHandler.gun_marker_ctrl.MODERN_HE_DAMAGE_ABSORPTION_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.gun_marker_ctrl.MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_SHIELDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.gun_marker_ctrl.VEHICLE_TRACE_BACKWARD_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.gun_marker_ctrl.VEHICLE_TRACE_FORWARD_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 154, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getCurrentShotInfo", 
    "_updateDispersionData", 
    "destroy", 
    "getPointsInside"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController._getCurrentShotInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController._updateDispersionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController.getPointsInside

- Kind: method
- Signature: (self, positions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ArtyHitMarkerController__tick", 
    "_getCurrentShotInfo", 
    "_updateDispersionData", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getPointsInside", 
    "setVisible"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController._ArtyHitMarkerController__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController._getCurrentShotInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController._updateDispersionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.getPointsInside

- Kind: method
- Signature: (self, positions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._BASE_PIERCING_PERCENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.gun_marker_ctrl._BINDING_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AIM_OFFSET", 
    "CLIENT_GUN_MARKER_DATA_PROVIDER", 
    "CLIENT_GUN_MARKER_STATE", 
    "CLIENT_SPG_GUN_MARKER_DATA_PROVIDER", 
    "CTRL_MODE_NAME", 
    "DUAL_ACC_GUN_MARKER_DATA_PROVIDER", 
    "DUAL_ACC_GUN_MARKER_STATE", 
    "GUN_MARKERS_FLAGS", 
    "MULTI_GUN_COLLISIONS", 
    "RANGE", 
    "SERVER_GUN_MARKER_DATA_PROVIDER", 
    "SERVER_GUN_MARKER_STATE", 
    "SERVER_SPG_GUN_MARKER_DATA_PROVIDER", 
    "SPG_SHOTS_INDICATOR_STATE", 
    "STRATEGIC_CAMERA", 
    "ZOOM_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_CRIT_ONLY_SHOT_RESULT", 
    "_CrosshairShotResults__collectDebugPiercingData", 
    "_CrosshairShotResults__isDestructibleComponent", 
    "_CrosshairShotResults__sendDebugInfo", 
    "_CrosshairShotResults__sessionProvider", 
    "_CrosshairShotResults__shotResultDefault", 
    "_CrosshairShotResults__shotResultModernHE", 
    "_MAX_HIT_ANGLE_BOUND", 
    "_PP_RANDOM_ADJUSTMENT_MAX", 
    "_PP_RANDOM_ADJUSTMENT_MIN", 
    "_SHELL_EXTRA_DATA", 
    "_computePenetrationArmor", 
    "_computePiercingPowerRandomization", 
    "_getAllCollisionDetails", 
    "_shouldRicochet", 
    "getShotResult", 
    "shellExtraData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__collectDebugPiercingData

- Kind: method
- Signature: (cls, piercingList, penetrationArmor, hitAngleCos, minPPower, maxPPower, piercingPercent, matInfo, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__isDestructibleComponent

- Kind: method
- Signature: (cls, entity, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__sendDebugInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__shotResultDefault

- Kind: method
- Signature: (cls, gunMarker, collisionsDetails, fullPiercingPower, shell, minPP, maxPP, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__shotResultModernHE

- Kind: method
- Signature: (cls, gunMarker, collisionsDetails, fullPiercingPower, shell, minPP, maxPP, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._computePenetrationArmor

- Kind: method
- Signature: (cls, shell, hitAngleCos, matInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._computePiercingPowerRandomization

- Kind: method
- Signature: (cls, shell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._getAllCollisionDetails

- Kind: method
- Signature: (cls, hitPoint, direction, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._shouldRicochet

- Kind: method
- Signature: (cls, shell, hitAngleCos, matInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults.getShotResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

### AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DebugGunMarkersDecorator__onTrackedGunUpdate", 
    "create", 
    "destroy", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator._DebugGunMarkersDecorator__onTrackedGunUpdate

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator.update

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_DefaultGunMarkerController__checkAndRecalculateIfPositionInExtremeProjection", 
    "_DefaultGunMarkerController__onScaleChanged", 
    "_DefaultGunMarkerController__updateScreenRatio", 
    "_OFFSET_DEFAULT_INERTNESS", 
    "_OFFSET_SLOWDOWN_INERTNESS", 
    "_getMarkerSize", 
    "_replayReader", 
    "_replayWriter", 
    "create", 
    "destroy", 
    "enable", 
    "getSizes", 
    "onRecreateDevice", 
    "setSizes", 
    "settingsCore", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._DefaultGunMarkerController__checkAndRecalculateIfPositionInExtremeProjection

- Kind: method
- Signature: (self, positionMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._DefaultGunMarkerController__onScaleChanged

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._DefaultGunMarkerController__updateScreenRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._getMarkerSize

- Kind: method
- Signature: (self, gunMarkerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._replayReader

- Kind: method
- Signature: (self, replayCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._replayWriter

- Kind: method
- Signature: (self, replayCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.getSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.setSizes

- Kind: method
- Signature: (self, newSizes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.update

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getMarkerSize", 
    "_replayReader", 
    "_replayWriter"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController._getMarkerSize

- Kind: method
- Signature: (self, gunMarkerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController._replayReader

- Kind: method
- Signature: (self, replayCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController._replayWriter

- Kind: method
- Signature: (self, replayCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._ENABLED_MAX_PROJECTION_CHECK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "setPosition", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController.setPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController.update

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_gunMarkersFlags", 
    "_updateMatrixProvider", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getPosition", 
    "getSizes", 
    "onRecreateDevice", 
    "reset", 
    "setFlag", 
    "setPosition", 
    "setSizes", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController._updateMatrixProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.getSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setFlag

- Kind: method
- Signature: (self, positive, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setSizes

- Kind: method
- Signature: (self, newSizes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.update

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_GunMarkersDPFactory__clientDataProvider", 
    "_GunMarkersDPFactory__clientSPGDataProvider", 
    "_GunMarkersDPFactory__dualAccDataProvider", 
    "_GunMarkersDPFactory__serverDataProvider", 
    "_GunMarkersDPFactory__serverSPGDataProvider", 
    "_makeDefaultProvider", 
    "_makeSPGProvider", 
    "getClientProvider", 
    "getClientSPGProvider", 
    "getDualAccuracyProvider", 
    "getServerProvider", 
    "getServerSPGProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory._makeDefaultProvider

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory._makeSPGProvider

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getClientProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getClientSPGProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getDualAccuracyProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getServerProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getServerSPGProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_GunMarkersDecorator__clientState", 
    "_GunMarkersDecorator__dualAccState", 
    "_GunMarkersDecorator__gunMarkersFlags", 
    "_GunMarkersDecorator__serverState", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getPosition", 
    "getSizes", 
    "onRecreateDevice", 
    "reset", 
    "setFlag", 
    "setPosition", 
    "setSizes", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.getPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.getSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setFlag

- Kind: method
- Signature: (self, positive, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setSizes

- Kind: method
- Signature: (self, newSizes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.update

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

### AvatarInputHandler.gun_marker_ctrl._IS_EXTENDED_GUN_MARKER_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AvatarInputHandler.gun_marker_ctrl._MARKER_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARTY_HIT_ENABLED", 
    "CLIENT_MODE_ENABLED", 
    "CONTROL_ENABLED", 
    "SERVER_MODE_ENABLED", 
    "UNDEFINED", 
    "VIDEO_MODE_ENABLED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._MARKER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLIENT", 
    "DUAL_ACC", 
    "SERVER", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._MAX_PROJECTION_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.gun_marker_ctrl._MAX_PROJECTION_ANGLE_COS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.gun_marker_ctrl._SHOT_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "EMPTY", 
    "GREAT_PIERCED", 
    "LITTLE_PIERCED", 
    "NOT_PIERCED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_BIG_RELAX_TIME", 
    "_SPGGunMarkerController__getCurrentRelaxTime", 
    "_SPGGunMarkerController__onGunShotChanged", 
    "_SPGGunMarkerController__updateRelaxTime", 
    "_getCurrentShotInfo", 
    "_gunRotator", 
    "_shotGravity", 
    "_shotSpeed", 
    "_size", 
    "_update", 
    "_updateDispersionData", 
    "disable", 
    "enable", 
    "reset", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._SPGGunMarkerController__getCurrentRelaxTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._SPGGunMarkerController__onGunShotChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._SPGGunMarkerController__updateRelaxTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._getCurrentShotInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._updateDispersionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.update

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

### AvatarInputHandler.gun_marker_ctrl._StandardShotResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_StandardShotResult__sessionProvider", 
    "getShotResult"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.gun_marker_ctrl._StandardShotResult.getShotResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._StandardShotResult"
}

### AvatarInputHandler.gun_marker_ctrl._USE_DEBUG_MARKERS_DECORATOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AvatarInputHandler.gun_marker_ctrl._calcScale

- Kind: function
- Signature: (worldMatrix, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl._computePiercingPowerRandomizationImpl

- Kind: function
- Signature: (piercingPowerRandomization, minimum, maximum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### AvatarInputHandler.gun_marker_ctrl._makeWorldMatrix

- Kind: function
- Signature: (positionMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl._setupGunMarkerSizeLimits

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl.almostZero

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl.computePiercingPowerAtDist

- Kind: function
- Signature: (piercingPowerDescription, dist, maxDist, piercingMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl.createArcadeArtilleryHit

- Kind: function
- Signature: (artyEquipmentUDO, areaRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl.createArtyHit

- Kind: function
- Signature: (artyEquipmentUDO, areaRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl.createGunMarker

- Kind: function
- Signature: (isStrategic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl.createShotResultResolver

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl.useClientGunMarker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl.useDefaultGunMarkers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.gun_marker_ctrl.useServerGunMarker

- Kind: function
- Signature: ()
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

- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__checkStateTriggers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__setDamageStickers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__setDamageStickersDelayed (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__setPickingEnabled (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__updateState (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.collideSegmentExt (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.drawEdge (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.getGuiNode (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.getMatinfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.getStateBounds (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isAlive (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isDestroyed (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isDestructibleComponent (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.onEnterWorld (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.onHealthChanged (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.onLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.prerequisites (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.removeEdge (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.set_damageStickers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.set_health (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.set_isActive (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.showDamageFromExplosion (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.showDamageFromShot (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isPlayerTeam (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity — INHERITS → BigWorld.Entity (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.GunMarkerEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.GunMarkerState — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.GunMarkerState.fromGunMarkerInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.GunMarkerState — INHERITS → aih_constants.GunMarkerState (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.create (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.disable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.enable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.getPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.getSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.reset (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.setFlag (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.setPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.setSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.setVisible (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.clear (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.fini (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.init (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.options (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.ISettingsCore.storages (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__getCollisionComponent (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__getDynamicImpulse (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__getImpulse (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__initAdditionalFilters (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__logVehicle (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onActivateAppearance (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onAppearanceReady (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onVehicleDeath (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__resetAppearance (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__setDamageStickers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__startWGPhysics (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__stopExtras (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__stopWGPhysics (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__updateModifiers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity._isDestructibleMayBeBroken (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.addCameraCollider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.addModel (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.calcMaxComponentIdx (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.changeVehicleExtrasSetting (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.collideSegmentExt (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.confirmTurretDetachment (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.deferredRespawnVehicle (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.delModel (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.drawEdge (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getAimParams (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getBounds (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getDescr (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getExtraHitPoint (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getGunBurstParams (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getMasterVehID (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getMatinfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getOptionalDevices (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getServerGunAngles (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getSiegeSwitchTimeLeft (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getSpeed (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getStunInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getVehicleMechanicComponent (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getVseContextInstance (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isAlive (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isOnFire (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isPitchHullAimingAvailable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.notifyInputKeysDown (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onActiveDualGunChanged (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onArenaDestroyed (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDebuffEffectApplied (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDestroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDynamicComponentCreated (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDynamicComponentDestroyed (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onEnterWorld (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onExtraHitted (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onHealthChanged (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onPushed (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onSiegeStateUpdated (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onStaticCollision (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onVehiclePickup (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.refreshNationalVoice (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.reload (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.removeCameraCollider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.removeEdge (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.resetProperties (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.respawnVehicle (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_burnoutLevel (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_crewCompactDescrs (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_customRoleSlotTypeId (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_damageStickers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_disabledSwitches (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_dotEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_engineMode (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_enhancements (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_gunAnglesPacked (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_health (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isBlockingCapture (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isCrewActive (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isHidden (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isSpeedCapturing (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isStrafing (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_perks (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_perksRibbonNotify (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_postmortemViewPointName (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_publicInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_publicStateModifiers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_quickShellChangerFactor (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_remoteCamera (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_setups (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_setupsIndexes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_siegeState (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_steeringAngles (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_stunInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_vehPostProgression (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_wheelsScroll (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_wheelsState (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.show (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showAmmoBayEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showDamageFromExplosion (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showDamageFromShot (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showRammingEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showShooting (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showSplashHitEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showVehicleCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.startGUIVisual (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.startVisual (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.stopGUIVisual (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.stopVisual (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.turnoffThrottle (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.updateLaserSight (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.updateStunInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.updateTimeBetweenShots (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.activeGunIndexes (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.battleModifiers (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.cameraTargetMatrix (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.dualGunIndex (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.events (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.hasMovingFlags (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.hasSpeedometer (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isEnteringWorld (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isMainMultiGun (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isPlayerTeam (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isPostmortemViewPointDefined (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isScout (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTrackWithinTrack (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTurretDetached (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTurretMarkedForDetachment (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isWheeledTech (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.label (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.maxHealth (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.quickShellChangerIsActive (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.speedInfo (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.twinGunIndexes (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.typeCompDescr (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsScrollFilters (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsScrollSmoothed (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsSteeringFilters (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsSteeringSmoothed (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — INHERITS → BigWorld.Entity (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController._getCurrentShotInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController._updateDispersionData (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController.getPointsInside (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController — INHERITS → AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController._ArtyHitMarkerController__tick (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController._getCurrentShotInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController._updateDispersionData (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.create (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.disable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.enable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.getPointsInside (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.setVisible (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController — INHERITS → AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._BINDING_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__collectDebugPiercingData (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__isDestructibleComponent (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__sendDebugInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__shotResultDefault (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__shotResultModernHE (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._computePenetrationArmor (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._computePiercingPowerRandomization (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._getAllCollisionDetails (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._shouldRicochet (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults.getShotResult (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator._DebugGunMarkersDecorator__onTrackedGunUpdate (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator.create (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator — INHERITS → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._DefaultGunMarkerController__checkAndRecalculateIfPositionInExtremeProjection (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._DefaultGunMarkerController__onScaleChanged (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._DefaultGunMarkerController__updateScreenRatio (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._getMarkerSize (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._replayReader (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._replayWriter (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.create (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.enable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.getSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.setSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController — INHERITS → AvatarInputHandler.gun_marker_ctrl._GunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController._getMarkerSize (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController._replayReader (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController._replayWriter (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController — INHERITS → AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController.setPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController — INHERITS → AvatarInputHandler.gun_marker_ctrl._GunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController._updateMatrixProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.create (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.disable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.enable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.getPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.getSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.reset (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setFlag (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setVisible (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkerController.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController — INHERITS → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory._makeDefaultProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory._makeSPGProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getClientProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getClientSPGProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getDualAccuracyProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getServerProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getServerSPGProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.create (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.disable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.enable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.getPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.getSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.reset (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setFlag (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setVisible (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator — INHERITS → AvatarInputHandler.gun_marker_ctrl.IGunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._MARKER_FLAG — INHERITS → __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._MARKER_TYPE — INHERITS → __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._SHOT_RESULT — INHERITS → __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._SPGGunMarkerController__getCurrentRelaxTime (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._SPGGunMarkerController__onGunShotChanged (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._SPGGunMarkerController__updateRelaxTime (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._getCurrentShotInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._updateDispersionData (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.disable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.enable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.reset (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController — INHERITS → AvatarInputHandler.gun_marker_ctrl._GunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._StandardShotResult — DECLARES_METHOD → AvatarInputHandler.gun_marker_ctrl._StandardShotResult.getShotResult (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._StandardShotResult — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.gun_marker_ctrl — IMPORTS → AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl — IMPORTS → GUI (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl — IMPORTS → aih_constants (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl — IMPORTS → constants (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:38Z | runtime_introspection | Read-only REPL inventory: 385 symbols and 373 relationships.
