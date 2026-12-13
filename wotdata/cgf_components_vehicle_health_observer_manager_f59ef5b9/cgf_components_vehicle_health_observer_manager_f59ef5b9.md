# cgf_components.vehicle_health_observer_manager runtime API

- Module: cgf_components.vehicle_health_observer_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:17Z
- Symbols: 163
- Resources: 0

## Runtime symbols

### cgf_components.vehicle_health_observer_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "SPECIAL_VEHICLE_HEALTH", 
    "StateSwitcherComponent", 
    "Vehicle", 
    "VehicleHealthObserverComponent", 
    "VehicleHealthObserverSystem", 
    "_logger", 
    "absolute_import", 
    "defaultdict", 
    "logging"
  ]
}

### cgf_components.vehicle_health_observer_manager.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.vehicle_health_observer_manager.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AMMO_BAY_DESTROYED", 
    "AMMO_BAY_EXPLODED", 
    "DESTR_BY_FALL_RAMMING", 
    "FUEL_EXPLODED", 
    "IS_AMMO_BAY_DESTROYED", 
    "IS_AMMO_BAY_EXPLODED", 
    "IS_DESTR_BY_FALL_RAMMING", 
    "IS_FUEL_EXPLODED", 
    "IS_TURRET_DETACHED", 
    "TURRET_DETACHED"
  ], 
  "bases": []
}

### cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_DESTROYED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH"
}

### cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_EXPLODED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH"
}

### cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH.IS_DESTR_BY_FALL_RAMMING

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH"
}

### cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH.IS_FUEL_EXPLODED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH"
}

### cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH.IS_TURRET_DETACHED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH"
}

### cgf_components.vehicle_health_observer_manager.StateSwitcherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CRITICAL_STATE", 
    "DAMAGED_STATE", 
    "NONE_STATE", 
    "NORMAL_STATE", 
    "getState", 
    "requestState"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.vehicle_health_observer_manager.StateSwitcherComponent.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getState(self: GenericComponents.StateSwitcherComponent) -> int


Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.StateSwitcherComponent"
}

### cgf_components.vehicle_health_observer_manager.StateSwitcherComponent.requestState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.StateSwitcherComponent"
}

### cgf_components.vehicle_health_observer_manager.Vehicle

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

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_health_observer_manager.Vehicle"
}

### cgf_components.vehicle_health_observer_manager.VehicleHealthObserverComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ObserverActivated", 
    "ObserverDeactivated", 
    "Reactions", 
    "SwitcherAccess", 
    "VehicleAccess", 
    "_VehicleHealthObserverSystem__determineState", 
    "_VehicleHealthObserverSystem__onHealthChanged", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem._VehicleHealthObserverSystem__determineState

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem"
}

### cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem._VehicleHealthObserverSystem__onHealthChanged

- Kind: method
- Signature: (self, vehicleID, newHealth, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem"
}

### cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem"
}

### cgf_components.vehicle_health_observer_manager._logger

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

### cgf_components.vehicle_health_observer_manager.defaultdict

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
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_DESTROYED (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_EXPLODED (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH.IS_DESTR_BY_FALL_RAMMING (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH.IS_FUEL_EXPLODED (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.SPECIAL_VEHICLE_HEALTH.IS_TURRET_DETACHED (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.StateSwitcherComponent — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.StateSwitcherComponent.getState (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.StateSwitcherComponent — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.StateSwitcherComponent.requestState (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.StateSwitcherComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.vehicle_health_observer_manager.VehicleHealthObserverComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem._VehicleHealthObserverSystem__determineState (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem._VehicleHealthObserverSystem__onHealthChanged (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem.update (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.VehicleHealthObserverSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.addModel (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.delModel (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getOptionalDevices (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.reload (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_health (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.show (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_METHOD → cgf_components.vehicle_health_observer_manager.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.events (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.isScout (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.label (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_health_observer_manager.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.vehicle_health_observer_manager.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- cgf_components.vehicle_health_observer_manager.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.vehicle_health_observer_manager.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.vehicle_health_observer_manager.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- cgf_components.vehicle_health_observer_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.vehicle_health_observer_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_components.vehicle_health_observer_manager — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.vehicle_health_observer_manager — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:29Z | runtime_introspection | Read-only REPL inventory: 163 symbols and 164 relationships.
