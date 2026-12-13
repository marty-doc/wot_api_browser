# AvatarVehiclesInfo runtime API

- Module: AvatarVehiclesInfo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:41Z
- Symbols: 160
- Resources: 0

## Runtime symbols

### AvatarVehiclesInfo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AvatarVehiclesInfo", 
    "AvatarVehiclesInfoBase", 
    "BigWorld", 
    "Vehicle", 
    "absolute_import"
  ]
}

### AvatarVehiclesInfo.AvatarVehiclesInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "setVehInfo_isAlive"
  ], 
  "bases": [
    "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
  ]
}

### AvatarVehiclesInfo.AvatarVehiclesInfo.setVehInfo_isAlive

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfo"
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "SET_VEH_INFO_FMT", 
    "_onVehicleUpdated", 
    "_updateVehicleInfo", 
    "avatar", 
    "setNested_vehiclesInfo", 
    "setSlice_vehiclesInfo", 
    "setVehInfo_fogOfWar", 
    "setVehInfo_frags", 
    "setVehInfo_isAlive", 
    "setVehInfo_isAvatarReady", 
    "setVehInfo_isTeamKiller", 
    "setVehInfo_position", 
    "setVehInfo_tkills"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase._onVehicleUpdated

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase._updateVehicleInfo

- Kind: method
- Signature: (self, vehInfo, diffBuffer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.avatar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setNested_vehiclesInfo

- Kind: method
- Signature: (self, changePath, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setSlice_vehiclesInfo

- Kind: method
- Signature: (self, changePath, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_fogOfWar

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_frags

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_isAlive

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_isAvatarReady

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_isTeamKiller

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_position

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_tkills

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfo.Vehicle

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

### AvatarVehiclesInfo.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarVehiclesInfo.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfo.AvatarVehiclesInfoBase._onVehicleUpdated (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfo.AvatarVehiclesInfoBase._updateVehicleInfo (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfo.AvatarVehiclesInfoBase.setNested_vehiclesInfo (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfo.AvatarVehiclesInfoBase.setSlice_vehiclesInfo (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_fogOfWar (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_frags (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_isAlive (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_isAvatarReady (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_isTeamKiller (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_position (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_tkills (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase — DECLARES_PROPERTY → AvatarVehiclesInfo.AvatarVehiclesInfoBase.avatar (Runtime property descriptor)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AvatarVehiclesInfo.AvatarVehiclesInfo — DECLARES_METHOD → AvatarVehiclesInfo.AvatarVehiclesInfo.setVehInfo_isAlive (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfo — INHERITS → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase (Runtime class __bases__)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.addCameraCollider (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.addModel (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.collideSegmentExt (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.delModel (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.drawEdge (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getAimParams (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getBounds (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getDescr (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getExtraHitPoint (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getGunBurstParams (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getMasterVehID (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getMatinfo (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getOptionalDevices (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getServerGunAngles (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getSpeed (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getStunInfo (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.getVseContextInstance (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.isAlive (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.isOnFire (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onArenaDestroyed (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onDestroy (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onEnterWorld (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onExtraHitted (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onHealthChanged (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onLeaveWorld (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onPushed (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onStaticCollision (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.onVehiclePickup (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.refreshNationalVoice (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.reload (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.removeCameraCollider (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.removeEdge (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.resetProperties (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.respawnVehicle (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_burnoutLevel (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_damageStickers (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_disabledSwitches (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_dotEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_engineMode (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_enhancements (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_health (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_isCrewActive (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_isHidden (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_isStrafing (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_perks (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_publicInfo (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_remoteCamera (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_setups (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_setupsIndexes (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_siegeState (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_steeringAngles (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_stunInfo (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_vehPostProgression (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_wheelsScroll (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.set_wheelsState (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.show (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.showCollisionEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.showDamageFromShot (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.showRammingEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.showShooting (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.showSplashHitEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.startGUIVisual (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.startVisual (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.stopGUIVisual (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.stopVisual (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.turnoffThrottle (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.updateLaserSight (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.updateStunInfo (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_METHOD → AvatarVehiclesInfo.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.activeGunIndexes (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.battleModifiers (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.dualGunIndex (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.events (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.hasMovingFlags (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.hasSpeedometer (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.isEnteringWorld (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.isMainMultiGun (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.isPlayerTeam (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.isScout (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.isTurretDetached (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.isWheeledTech (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.label (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.maxHealth (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.speedInfo (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.twinGunIndexes (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.typeCompDescr (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — DECLARES_PROPERTY → AvatarVehiclesInfo.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- AvatarVehiclesInfo.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- AvatarVehiclesInfo.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- AvatarVehiclesInfo — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:41Z | runtime_introspection | Read-only REPL inventory: 160 symbols and 162 relationships.
