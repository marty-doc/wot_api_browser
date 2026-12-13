# cgf_components.audition_component_2d runtime API

- Module: cgf_components.audition_component_2d
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:11Z
- Symbols: 151
- Resources: 0

## Runtime symbols

### cgf_components.audition_component_2d

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Audition2D", 
    "AuditionsSystem", 
    "CGF", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "Vehicle", 
    "absolute_import"
  ]
}

### cgf_components.audition_component_2d.Audition2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isPlayer"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.audition_component_2d.Audition2D.isPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.audition_component_2d.Audition2D"
}

### cgf_components.audition_component_2d.AuditionsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "VehicleAccess", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.audition_component_2d.AuditionsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.AuditionsSystem"
}

### cgf_components.audition_component_2d.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.audition_component_2d.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.audition_component_2d.Vehicle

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

### cgf_components.audition_component_2d.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components.audition_component_2d.Audition2D — DECLARES_PROPERTY → cgf_components.audition_component_2d.Audition2D.isPlayer (Runtime property descriptor)
- cgf_components.audition_component_2d.Audition2D — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.audition_component_2d.AuditionsSystem — DECLARES_METHOD → cgf_components.audition_component_2d.AuditionsSystem.update (Runtime class dictionary)
- cgf_components.audition_component_2d.AuditionsSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.addModel (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.delModel (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getOptionalDevices (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.reload (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_health (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.show (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_METHOD → cgf_components.audition_component_2d.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.events (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.isScout (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.label (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — DECLARES_PROPERTY → cgf_components.audition_component_2d.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- cgf_components.audition_component_2d.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.audition_component_2d.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.audition_component_2d — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:24Z | runtime_introspection | Read-only REPL inventory: 151 symbols and 151 relationships.
