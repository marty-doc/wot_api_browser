# battle_royale.abilities.adaptation_restore_health runtime API

- Module: battle_royale.abilities.adaptation_restore_health
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:49Z
- Symbols: 191
- Resources: 0

## Runtime symbols

### battle_royale.abilities.adaptation_restore_health

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AdaptationHealthRestoreAbilityPart", 
    "AdaptationHealthRestoreEffectArea", 
    "AdaptationHealthRestoreEffectSystem", 
    "BattleRoyaleAbilities", 
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "GenericComponents", 
    "IS_CLIENT", 
    "ResourceLoaded", 
    "Triggers", 
    "UpgradeInProgressComponent", 
    "Vehicle", 
    "VehicleAdaptationHealthRestoreComponent", 
    "_ROOT_NODE_NAME", 
    "_START_ANIMATION_THRESHOLD", 
    "_logger", 
    "absolute_import", 
    "loadAppearancePrefab", 
    "logging", 
    "partial", 
    "registerComponent", 
    "typing", 
    "vehicles"
  ]
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreAbilityPart

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "cycleAnimation", 
    "domain", 
    "editorTitle", 
    "endAnimation", 
    "startAnimation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "teamMateRestoringRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "HealthRestoreCreated", 
    "Reactions", 
    "RemoveDelayedAccess", 
    "ResourceActivated", 
    "RestoreAbilityPartAccess", 
    "TransformAccess", 
    "UpdateProgressDeactivated", 
    "VehicleAccess", 
    "VehicleAdaptationAccess", 
    "VehicleAdaptationActivated", 
    "VehicleAdaptationDeactivated", 
    "calculateEquipmentTime", 
    "createParts", 
    "findEffectRoots", 
    "findEquipComp", 
    "getChildren", 
    "getEquipment", 
    "getVehicleAppearance", 
    "hideHealthGlowEffect", 
    "inBattleUpgradeCompleted", 
    "initializeEffect", 
    "iterParts", 
    "loadPostEffect", 
    "onBWComponentAdded", 
    "onResourcesLoaded", 
    "onResourcesLoadedAdded", 
    "scheduleDestroy", 
    "showHealthGlowEffect", 
    "spawnCycleAnimation", 
    "spawnEffect", 
    "spawnEndAnimation", 
    "spawnStartAnimation", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.calculateEquipmentTime

- Kind: method
- Signature: (cls, bwComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.createParts

- Kind: method
- Signature: (self, config, appearance, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.findEffectRoots

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.findEquipComp

- Kind: method
- Signature: (self, gameObject, vehicleAdaptationAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.getChildren

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.getEquipment

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.getVehicleAppearance

- Kind: method
- Signature: (gameObject, vehicleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.hideHealthGlowEffect

- Kind: method
- Signature: (self, bwComponent, entityGameObject, restoreAbilityAccess, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.inBattleUpgradeCompleted

- Kind: method
- Signature: (self, gameObject, vehicleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.initializeEffect

- Kind: method
- Signature: (self, effectGO, effectComponent, vehicleAdaptationAccess, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.iterParts

- Kind: method
- Signature: (self, effectRoot, restoreAbilityAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.loadPostEffect

- Kind: method
- Signature: (cls, postEffectTarget, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.onBWComponentAdded

- Kind: method
- Signature: (self, gameObject, vehicleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.onResourcesLoaded

- Kind: method
- Signature: (self, vehicleAdaptationAccess, effectGO, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.onResourcesLoadedAdded

- Kind: method
- Signature: (self, resource, effectRoot, restoreAbilityAccess, vehicleAdaptationAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.scheduleDestroy

- Kind: method
- Signature: (self, effectRoot, duration, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.showHealthGlowEffect

- Kind: method
- Signature: (self, gameObject, vehicleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnCycleAnimation

- Kind: method
- Signature: (self, partComponent, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnEndAnimation

- Kind: method
- Signature: (self, partComponent, gameObject, effectRoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnStartAnimation

- Kind: method
- Signature: (self, partComponent, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

### battle_royale.abilities.adaptation_restore_health.BattleRoyaleEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.adaptation_restore_health.ComponentProperty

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

### battle_royale.abilities.adaptation_restore_health.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.ComponentProperty"
}

### battle_royale.abilities.adaptation_restore_health.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.ComponentProperty"
}

### battle_royale.abilities.adaptation_restore_health.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.ComponentProperty"
}

### battle_royale.abilities.adaptation_restore_health.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.ComponentProperty"
}

### battle_royale.abilities.adaptation_restore_health.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.ComponentProperty"
}

### battle_royale.abilities.adaptation_restore_health.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.abilities.adaptation_restore_health.ResourceLoaded

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.adaptation_restore_health.UpgradeInProgressComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.adaptation_restore_health.Vehicle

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

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

### battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_VehicleAdaptationHealthRestoreComponent__MARKER_ID", 
    "_VehicleAdaptationHealthRestoreComponent__TIMER_VIEW_ID", 
    "_getDuration", 
    "_onAvatarReady", 
    "getEquipment", 
    "set_restoreHealth"
  ], 
  "bases": [
    "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
  ]
}

### battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent._getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent"
}

### battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent"
}

### battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent.getEquipment

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent"
}

### battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent.set_restoreHealth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent"
}

### battle_royale.abilities.adaptation_restore_health._ROOT_NODE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.abilities.adaptation_restore_health._START_ANIMATION_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battle_royale.abilities.adaptation_restore_health._logger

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

### battle_royale.abilities.adaptation_restore_health.loadAppearancePrefab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.abilities.adaptation_restore_health.partial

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

### battle_royale.abilities.adaptation_restore_health.registerComponent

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

- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreAbilityPart — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectArea — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.calculateEquipmentTime (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.createParts (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.findEffectRoots (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.findEquipComp (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.getChildren (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.getEquipment (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.getVehicleAppearance (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.hideHealthGlowEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.inBattleUpgradeCompleted (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.initializeEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.iterParts (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.loadPostEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.onBWComponentAdded (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.onResourcesLoaded (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.onResourcesLoadedAdded (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.scheduleDestroy (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.showHealthGlowEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnCycleAnimation (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnEndAnimation (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnStartAnimation (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.update (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.ComponentProperty — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.ResourceLoaded — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.UpgradeInProgressComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent._getDuration (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent._onAvatarReady (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent.getEquipment (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent.set_restoreHealth (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent — INHERITS → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.addCameraCollider (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.addModel (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.collideSegmentExt (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.delModel (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.drawEdge (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getAimParams (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getBounds (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getDescr (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getExtraHitPoint (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getGunBurstParams (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getMasterVehID (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getMatinfo (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getOptionalDevices (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getServerGunAngles (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getSpeed (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getStunInfo (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.getVseContextInstance (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.isAlive (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.isOnFire (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onArenaDestroyed (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onDestroy (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onEnterWorld (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onExtraHitted (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onHealthChanged (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onLeaveWorld (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onPushed (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onStaticCollision (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.onVehiclePickup (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.refreshNationalVoice (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.reload (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.removeCameraCollider (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.removeEdge (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.resetProperties (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.respawnVehicle (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_burnoutLevel (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_damageStickers (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_disabledSwitches (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_dotEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_engineMode (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_enhancements (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_health (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_isCrewActive (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_isHidden (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_isStrafing (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_perks (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_publicInfo (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_remoteCamera (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_setups (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_setupsIndexes (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_siegeState (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_steeringAngles (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_stunInfo (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_vehPostProgression (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_wheelsScroll (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.set_wheelsState (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.show (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.showCollisionEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.showDamageFromShot (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.showRammingEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.showShooting (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.showSplashHitEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.startGUIVisual (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.startVisual (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.stopGUIVisual (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.stopVisual (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.turnoffThrottle (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.updateLaserSight (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.updateStunInfo (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_METHOD → battle_royale.abilities.adaptation_restore_health.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.activeGunIndexes (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.battleModifiers (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.dualGunIndex (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.events (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.hasMovingFlags (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.hasSpeedometer (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.isEnteringWorld (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.isMainMultiGun (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.isPlayerTeam (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.isScout (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.isTurretDetached (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.isWheeledTech (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.label (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.maxHealth (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.speedInfo (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.twinGunIndexes (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.typeCompDescr (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — DECLARES_PROPERTY → battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.abilities.adaptation_restore_health — IMPORTS → BattleRoyaleAbilities (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health — IMPORTS → CGF (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health — IMPORTS → GenericComponents (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health — IMPORTS → Triggers (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health — IMPORTS → items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health — IMPORTS → logging (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:49Z | runtime_introspection | Read-only REPL inventory: 191 symbols and 195 relationships.
