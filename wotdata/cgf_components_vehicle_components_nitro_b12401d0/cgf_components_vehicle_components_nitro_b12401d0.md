# cgf_components.vehicle_components.nitro runtime API

- Module: cgf_components.vehicle_components.nitro
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:29Z
- Symbols: 190
- Resources: 0

## Runtime symbols

### cgf_components.vehicle_components.nitro

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "CustomEffectManager", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "NITRO_COUNT_KEY", 
    "NitroExhaustEffect", 
    "VariableStorageComponent", 
    "Vehicle", 
    "VehicleNitroExhaustEffectComponent", 
    "VehicleNitroExhaustEffectComponentSystem", 
    "absolute_import", 
    "enum", 
    "logger", 
    "logging", 
    "registerComponent", 
    "typing"
  ]
}

### cgf_components.vehicle_components.nitro.ComponentProperty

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

### cgf_components.vehicle_components.nitro.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.ComponentProperty"
}

### cgf_components.vehicle_components.nitro.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.ComponentProperty"
}

### cgf_components.vehicle_components.nitro.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.ComponentProperty"
}

### cgf_components.vehicle_components.nitro.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_components.nitro.ComponentProperty"
}

### cgf_components.vehicle_components.nitro.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_components.nitro.ComponentProperty"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_CustomEffectManager__correctWaterNodes", 
    "_CustomEffectManager__createChassisCenterNodes", 
    "_CustomEffectManager__getScrollParams", 
    "_DRAW_ORDER_IDX", 
    "_LEFT_TRACK", 
    "_RIGHT_TRACK", 
    "activate", 
    "deactivate", 
    "destroy", 
    "disableDefaultSelectors", 
    "disableSelectors", 
    "domain", 
    "enable", 
    "enableSelectors", 
    "getParameter", 
    "onGearUp", 
    "remapNode", 
    "scheduleResetForEffect", 
    "setVehicle", 
    "setWheelsData", 
    "update", 
    "userVisible", 
    "variables", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_components.nitro.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Kind: method
- Signature: (self, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager._CustomEffectManager__getScrollParams

- Kind: method
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.disableDefaultSelectors

- Kind: method
- Signature: (self, disableChassis, disableHull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.disableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.enableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.getParameter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.onGearUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.remapNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.scheduleResetForEffect

- Kind: method
- Signature: (self, varName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.setWheelsData

- Kind: method
- Signature: (self, typeDescriptor, wheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.update

- Kind: method
- Signature: (self, wheelsAnimator, engineState, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.CustomEffectManager.variables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

### cgf_components.vehicle_components.nitro.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.vehicle_components.nitro.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.vehicle_components.nitro.NITRO_COUNT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### cgf_components.vehicle_components.nitro.NitroExhaustEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BR_NITRO", 
    "FORSAGE_DIESEL", 
    "FORSAGE_GAS", 
    "NO_NITRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### cgf_components.vehicle_components.nitro.VariableStorageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getVarVal", 
    "modify"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.vehicle_components.nitro.VariableStorageComponent.getVarVal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant


Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.VariableStorageComponent"
}

### cgf_components.vehicle_components.nitro.VariableStorageComponent.modify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.VariableStorageComponent"
}

### cgf_components.vehicle_components.nitro.Vehicle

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

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "category", 
    "clear", 
    "destroy", 
    "domain", 
    "editorTitle", 
    "effect", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent"
}

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent"
}

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent.initialize

- Kind: method
- Signature: (self, vehGO, effectMgrGo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent"
}

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EffectMgrAccess", 
    "NitroActivated", 
    "NitroDeactivated", 
    "NitroRemoved", 
    "Reactions", 
    "VehicleVarAccess", 
    "_changeAppliedNitroCount", 
    "_isVehicleValid", 
    "_onNitroActivated", 
    "_onNitroDeactivated", 
    "_setNitroEffect", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._changeAppliedNitroCount

- Kind: method
- Signature: (vehGo, varStorage, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem"
}

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._isVehicleValid

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem"
}

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._onNitroActivated

- Kind: method
- Signature: (self, go, component, vehVarAccess, effectMgrAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem"
}

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._onNitroDeactivated

- Kind: method
- Signature: (self, go, component, vehVarAccess, effectMgrAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem"
}

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._setNitroEffect

- Kind: method
- Signature: (effectMgr, nitro)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem"
}

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem"
}

### cgf_components.vehicle_components.nitro.logger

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

### cgf_components.vehicle_components.nitro.registerComponent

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

- cgf_components.vehicle_components.nitro.ComponentProperty — DECLARES_METHOD → cgf_components.vehicle_components.nitro.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.ComponentProperty — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.ComponentProperty.index (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.ComponentProperty — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.ComponentProperty — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.ComponentProperty.name (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.ComponentProperty — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.activate (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.deactivate (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.destroy (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.disableSelectors (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.enable (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.enableSelectors (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.getParameter (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.onGearUp (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.remapNode (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.setVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.setWheelsData (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_METHOD → cgf_components.vehicle_components.nitro.CustomEffectManager.update (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.CustomEffectManager.variables (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.CustomEffectManager — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.NitroExhaustEffect — INHERITS → enum.IntEnum (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.VariableStorageComponent — DECLARES_METHOD → cgf_components.vehicle_components.nitro.VariableStorageComponent.getVarVal (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VariableStorageComponent — DECLARES_METHOD → cgf_components.vehicle_components.nitro.VariableStorageComponent.modify (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VariableStorageComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem — DECLARES_METHOD → cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._changeAppliedNitroCount (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem — DECLARES_METHOD → cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._isVehicleValid (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem — DECLARES_METHOD → cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._onNitroActivated (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem — DECLARES_METHOD → cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._onNitroDeactivated (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem — DECLARES_METHOD → cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._setNitroEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem — DECLARES_METHOD → cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem.update (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent — DECLARES_METHOD → cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent.clear (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent — DECLARES_METHOD → cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent.destroy (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent — DECLARES_METHOD → cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent.initialize (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.addModel (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.delModel (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getOptionalDevices (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.reload (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_health (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.show (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_METHOD → cgf_components.vehicle_components.nitro.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.events (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.isScout (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.label (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — DECLARES_PROPERTY → cgf_components.vehicle_components.nitro.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.vehicle_components.nitro — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.vehicle_components.nitro — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.vehicle_components.nitro — IMPORTS → enum (Runtime module namespace reference)
- cgf_components.vehicle_components.nitro — IMPORTS → logging (Runtime module namespace reference)
- cgf_components.vehicle_components.nitro — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:29Z | runtime_introspection | Read-only REPL inventory: 190 symbols and 191 relationships.
