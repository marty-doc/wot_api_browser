# cgf_components.vehicle_components.avatar_attached_vehicle_watcher runtime API

- Module: cgf_components.vehicle_components.avatar_attached_vehicle_watcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:29Z
- Symbols: 173
- Resources: 0

## Runtime symbols

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ActiveForTypes", 
    "AvatarAttachedVehicleWatcherComponent", 
    "AvatarAttachedVehicleWatcherSystem", 
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "EventsSubscriber", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "Vehicle", 
    "_logger", 
    "absolute_import", 
    "enum", 
    "logging", 
    "partial", 
    "registerComponent", 
    "typing"
  ]
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ActiveForTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ENEMIES", 
    "OTHERS", 
    "SELF", 
    "TEAMMATES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "activeFor", 
    "category", 
    "clear", 
    "destroy", 
    "domain", 
    "editorTitle", 
    "subscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent.subscribe

- Kind: method
- Signature: (self, event, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "Reactions", 
    "VehicleAccess", 
    "WatcherActivated", 
    "WatcherDeactivated", 
    "WatcherRemoved", 
    "_activate", 
    "_deactivate", 
    "_onActivated", 
    "_shouldBeActive", 
    "_updateHierarchy", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._activate

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._deactivate

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._onActivated

- Kind: method
- Signature: (self, go, component, vehAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._shouldBeActive

- Kind: method
- Signature: (attachedVehicle, currentVehicle, activeFor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._updateHierarchy

- Kind: method
- Signature: (self, go, vehGO, activeFor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.addCallbackOnUnsubscribe

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.subscribeToContextEvent

- Kind: method
- Signature: (self, event, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.subscribeToEvent

- Kind: method
- Signature: (self, event, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.unsubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle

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

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher._logger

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

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.partial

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

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.registerComponent

- Kind: function
- Signature: (cls)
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

- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ActiveForTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent.clear (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent.destroy (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent.subscribe (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._activate (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._deactivate (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._onActivated (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._shouldBeActive (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._updateHierarchy (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem.update (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.index (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.name (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.addModel (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.delModel (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getOptionalDevices (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.reload (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_health (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.show (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.events (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isScout (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.label (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher — IMPORTS → enum (Runtime module namespace reference)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher — IMPORTS → logging (Runtime module namespace reference)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:29Z | runtime_introspection | Read-only REPL inventory: 173 symbols and 176 relationships.
