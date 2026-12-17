# AvatarInputHandler.spg_marker_helpers.spg_marker_helpers runtime API

- Module: AvatarInputHandler.spg_marker_helpers.spg_marker_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:19Z
- Symbols: 153
- Resources: 0

## Runtime symbols

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AimingSystems", 
    "BigWorld", 
    "CollisionStrategy", 
    "IntEnum", 
    "SPGShotResultEnum", 
    "VehicleEntity", 
    "_SPG_SHOT_RESULT_TOLERANCE", 
    "absolute_import", 
    "division", 
    "getSPGShotFlyTime", 
    "getSPGShotResult", 
    "getVehicleShotSpeedByFactors", 
    "math_utils"
  ]
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.CollisionStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COLLIDE_DYNAMIC_AND_STATIC", 
    "COLLIDE_VEHICLES_AND_STATIC_SCENE", 
    "getCollisionFunction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.CollisionStrategy.getCollisionFunction

- Kind: method
- Signature: (cls, collisionStrategy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.CollisionStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "collisionStrategy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/AimingSystems/__init__.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.SPGShotResultEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIT", 
    "NOT_HIT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 148, 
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

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "speed", 
      "maxHealth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "logger", 
      "msg"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1752, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appearance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDeadStarted"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "energy", 
      "destrMaxHealth", 
      "hitPoint", 
      "surfNormal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "energy", 
      "effectIdx", 
      "hitPoint", 
      "normal", 
      "isTrackCollision", 
      "damageFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "endTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "addedExtras", 
      "removedExtras"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "chunkID", 
      "itemIndex", 
      "matKind", 
      "itemFilename", 
      "itemScale", 
      "vehSpeed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extraName", 
      "newValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startPoint", 
      "endPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleObj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceSimpleEdge"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnCompactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "partIndex", 
      "matKind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanicKey"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contextName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "movementDir", 
      "rotationDir", 
      "handbrakeFired"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dualGunIndex", 
      "switchTimes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "applied"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extraIndex", 
      "hitPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "newHealth", 
      "oldHealth", 
      "attackerID", 
      "attackReasonID", 
      "attackReasonExtID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "z"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newState", 
      "timeToNextMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "energy", 
      "point", 
      "normal", 
      "miscFlags", 
      "damage", 
      "destrEffectIdx", 
      "destrMaxHealth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceSimpleEdge"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vID", 
      "compactDescr", 
      "outfitCompactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_None"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "mode", 
      "fireballVolume", 
      "projectedTurretSpeed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "hitPos", 
      "collisionEffectName", 
      "collisionNormal", 
      "isTracks", 
      "damageFactor", 
      "impulse", 
      "pcEnergy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "collisionVehicle", 
      "", 
      "False", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "attackerID", 
      "center", 
      "effectsIndex", 
      "damage", 
      "damageFactor", 
      "gunInstallationIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "attackerID", 
      "hitPoints", 
      "effectsIndex", 
      "prefabEffIndex", 
      "damage", 
      "damageFactor", 
      "lastMaterialIsShield", 
      "shellVelocity", 
      "gunInstallationIndex"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "energy", 
      "speedDiff", 
      "point"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "burstCount", 
      "currentGuns", 
      "shellType", 
      "isPredictedShot"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectsIndex", 
      "damageFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pos", 
      "delta_spd", 
      "energy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isTakesAim", 
      "beamMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers._SPG_SHOT_RESULT_TOLERANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.getSPGShotFlyTime

- Kind: function
- Signature: (targetPosition, shotVelVector, shotPos, maxDistance, shotVel, vehAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "targetPosition", 
      "shotVelVector", 
      "shotPos", 
      "maxDistance", 
      "shotVel", 
      "vehAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/spg_marker_helpers/spg_marker_helpers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.getSPGShotResult

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "targetPosition", 
      "shotIdx", 
      "shotPos", 
      "shotVel", 
      "shotGravity", 
      "player", 
      "target"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/spg_marker_helpers/spg_marker_helpers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.getVehicleShotSpeedByFactors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "factors", 
      "speed", 
      "gravity", 
      "factorName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1.0", 
      "gunShotsSpeed"
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.CollisionStrategy — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.CollisionStrategy.getCollisionFunction (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.CollisionStrategy — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.SPGShotResultEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__getCollisionComponent (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__getDynamicImpulse (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__getImpulse (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__initAdditionalFilters (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__logVehicle (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onActivateAppearance (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onAppearanceReady (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onVehicleDeath (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__resetAppearance (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__setDamageStickers (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__startWGPhysics (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__stopExtras (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__stopWGPhysics (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__updateModifiers (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._isDestructibleMayBeBroken (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.addCameraCollider (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.addModel (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.calcMaxComponentIdx (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.changeVehicleExtrasSetting (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.collideSegmentExt (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.confirmTurretDetachment (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.deferredRespawnVehicle (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.delModel (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.drawEdge (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getAimParams (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getBounds (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getDescr (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getExtraHitPoint (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getGunBurstParams (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getMasterVehID (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getMatinfo (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getOptionalDevices (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getServerGunAngles (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getSiegeSwitchTimeLeft (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getSpeed (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getStunInfo (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getVehicleMechanicComponent (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getVseContextInstance (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isAlive (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isOnFire (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isPitchHullAimingAvailable (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.notifyInputKeysDown (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onActiveDualGunChanged (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onArenaDestroyed (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDebuffEffectApplied (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDestroy (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDynamicComponentCreated (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDynamicComponentDestroyed (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onEnterWorld (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onExtraHitted (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onHealthChanged (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onPushed (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onSiegeStateUpdated (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onStaticCollision (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onVehiclePickup (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.refreshNationalVoice (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.reload (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.removeCameraCollider (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.removeEdge (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.resetProperties (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.respawnVehicle (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_burnoutLevel (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_crewCompactDescrs (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_customRoleSlotTypeId (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_damageStickers (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_disabledSwitches (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_dotEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_engineMode (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_enhancements (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_gunAnglesPacked (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_health (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isBlockingCapture (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isCrewActive (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isHidden (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isSpeedCapturing (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isStrafing (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_perks (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_perksRibbonNotify (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_postmortemViewPointName (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_publicInfo (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_publicStateModifiers (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_quickShellChangerFactor (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_remoteCamera (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_setups (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_setupsIndexes (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_siegeState (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_steeringAngles (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_stunInfo (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_vehPostProgression (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_wheelsScroll (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_wheelsState (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.show (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showAmmoBayEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showDamageFromExplosion (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showDamageFromShot (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showRammingEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showShooting (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showSplashHitEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showVehicleCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.startGUIVisual (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.startVisual (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.stopGUIVisual (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.stopVisual (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.turnoffThrottle (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.updateLaserSight (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.updateStunInfo (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_METHOD → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.updateTimeBetweenShots (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.activeGunIndexes (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.battleModifiers (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.cameraTargetMatrix (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.dualGunIndex (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.events (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.hasMovingFlags (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.hasSpeedometer (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isEnteringWorld (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isMainMultiGun (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isPlayerTeam (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isPostmortemViewPointDefined (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isScout (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTrackWithinTrack (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTurretDetached (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTurretMarkedForDetachment (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isWheeledTech (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.label (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.maxHealth (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.quickShellChangerIsActive (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.speedInfo (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.twinGunIndexes (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.typeCompDescr (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsScrollFilters (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsScrollSmoothed (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsSteeringFilters (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — DECLARES_PROPERTY → AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsSteeringSmoothed (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — INHERITS → BigWorld.Entity (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers — IMPORTS → AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:19Z | runtime_introspection | Read-only REPL inventory: 153 symbols and 154 relationships.
