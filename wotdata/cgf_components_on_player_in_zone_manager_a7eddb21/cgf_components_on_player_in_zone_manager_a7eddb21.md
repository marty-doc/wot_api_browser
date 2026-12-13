# cgf_components.on_player_in_zone_manager runtime API

- Module: cgf_components.on_player_in_zone_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:14Z
- Symbols: 201
- Resources: 0

## Runtime symbols

### cgf_components.on_player_in_zone_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AreaTriggerComponent", 
    "BigWorld", 
    "CGF", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "List", 
    "Math", 
    "OnPlayerInZoneComponent", 
    "OnPlayerInZoneSystem", 
    "Optional", 
    "OrderedDict", 
    "Vehicle", 
    "_ActivePrefabInfo", 
    "_isAvatarReady", 
    "absolute_import", 
    "defaultdict", 
    "g_playerEvents", 
    "isPlayerAvatar", 
    "namedtuple", 
    "partial"
  ]
}

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addEnterReaction", 
    "addExitReaction", 
    "addFilter", 
    "getObjectsInProximity", 
    "removeEnterReaction", 
    "removeExitReaction"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent.addEnterReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addEnterReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.AreaTriggerComponent"
}

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent.addExitReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addExitReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.AreaTriggerComponent"
}

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent.addFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addFilter(self: Triggers.AreaTriggerComponent, filter: BW::ScriptObject, dynamic: bool = False) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.AreaTriggerComponent"
}

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent.getObjectsInProximity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.AreaTriggerComponent"
}

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent.removeEnterReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeEnterReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.AreaTriggerComponent"
}

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent.removeExitReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeExitReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.AreaTriggerComponent"
}

### cgf_components.on_player_in_zone_manager.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.on_player_in_zone_manager.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.on_player_in_zone_manager.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "enterReactionID", 
    "exitReactionID", 
    "prefabPath"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent.enterReactionID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent.exitReactionID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent.prefabPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "PlayerZoneAccess", 
    "PlayerZoneActivated", 
    "PlayerZoneDeactivated", 
    "Reactions", 
    "VehicleAccess", 
    "_OnPlayerInZoneSystem__onAvatarReady", 
    "_OnPlayerInZoneSystem__onAvatarVehicleChanged", 
    "_OnPlayerInZoneSystem__onEnterReaction", 
    "_OnPlayerInZoneSystem__onExitReaction", 
    "_OnPlayerInZoneSystem__onPrefabLoaded", 
    "_OnPlayerInZoneSystem__onVehicleLeaveWorld", 
    "_OnPlayerInZoneSystem__removeActivePrefab", 
    "_OnPlayerInZoneSystem__updatePlayerPrefab", 
    "onAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onEnterReaction

- Kind: method
- Signature: (self, who, where)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onExitReaction

- Kind: method
- Signature: (self, who, where)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onPrefabLoaded

- Kind: method
- Signature: (self, vehicleId, prefabPath, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__removeActivePrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__updatePlayerPrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onAdded

- Kind: method
- Signature: (self, component, trigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onRemoved

- Kind: method
- Signature: (self, component, trigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

### cgf_components.on_player_in_zone_manager.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### cgf_components.on_player_in_zone_manager.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

### cgf_components.on_player_in_zone_manager.Vehicle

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

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ActivePrefabInfo(vehicleId, prefabPath, prefabGO)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "prefabGO", 
    "prefabPath", 
    "vehicleId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager._ActivePrefabInfo"
}

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ActivePrefabInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager._ActivePrefabInfo"
}

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ActivePrefabInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "cgf_components.on_player_in_zone_manager._ActivePrefabInfo"
}

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo.prefabGO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager._ActivePrefabInfo"
}

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo.prefabPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager._ActivePrefabInfo"
}

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo.vehicleId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager._ActivePrefabInfo"
}

### cgf_components.on_player_in_zone_manager._isAvatarReady

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cgf_components.on_player_in_zone_manager.defaultdict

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

### cgf_components.on_player_in_zone_manager.g_playerEvents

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

### cgf_components.on_player_in_zone_manager.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cgf_components.on_player_in_zone_manager.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cgf_components.on_player_in_zone_manager.partial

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

- cgf_components.on_player_in_zone_manager.AreaTriggerComponent — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.AreaTriggerComponent.addEnterReaction (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.AreaTriggerComponent.addExitReaction (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.AreaTriggerComponent.addFilter (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.AreaTriggerComponent.removeEnterReaction (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.AreaTriggerComponent.removeExitReaction (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.AreaTriggerComponent.getObjectsInProximity (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.List — INHERITS → __builtin__.list (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent.enterReactionID (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent.exitReactionID (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent.prefabPath (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarReady (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarVehicleChanged (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onEnterReaction (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onExitReaction (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onPrefabLoaded (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onVehicleLeaveWorld (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__removeActivePrefab (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__updatePlayerPrefab (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onAdded (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onRemoved (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.update (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.clear (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.copy (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.fromkeys (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.items (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.iteritems (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.iterkeys (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.itervalues (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.keys (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.move_to_end (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.pop (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.popitem (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.setdefault (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.update (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.OrderedDict.values (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.addModel (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.delModel (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getOptionalDevices (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.reload (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_health (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.show (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_METHOD → cgf_components.on_player_in_zone_manager.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.events (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.isScout (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.label (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo — DECLARES_METHOD → cgf_components.on_player_in_zone_manager._ActivePrefabInfo._asdict (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo — DECLARES_METHOD → cgf_components.on_player_in_zone_manager._ActivePrefabInfo._make (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo — DECLARES_METHOD → cgf_components.on_player_in_zone_manager._ActivePrefabInfo._replace (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager._ActivePrefabInfo.prefabGO (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager._ActivePrefabInfo.prefabPath (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo — DECLARES_PROPERTY → cgf_components.on_player_in_zone_manager._ActivePrefabInfo.vehicleId (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- cgf_components.on_player_in_zone_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_components.on_player_in_zone_manager — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.on_player_in_zone_manager — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:27Z | runtime_introspection | Read-only REPL inventory: 201 symbols and 202 relationships.
