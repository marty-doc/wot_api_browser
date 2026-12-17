# cgf_components.gun_audition_component runtime API

- Module: cgf_components.gun_audition_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:31Z
- Symbols: 152
- Resources: 0

## Runtime symbols

### cgf_components.gun_audition_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CGF", 
    "GunAudition", 
    "GunAuditionsSystem", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "Vehicle", 
    "absolute_import"
  ]
}

### cgf_components.gun_audition_component.GunAudition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isPlayer"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.gun_audition_component.GunAudition.isPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.gun_audition_component.GunAudition"
}

### cgf_components.gun_audition_component.GunAuditionsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GunAuditionActivated", 
    "Reactions", 
    "VehicleAccess", 
    "onGunAuditionAdded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.gun_audition_component.GunAuditionsSystem.onGunAuditionAdded

- Kind: method
- Signature: (self, gameObject, gunAudition, vehicleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.GunAuditionsSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "gunAudition", 
      "vehicleAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/gun_audition_component.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.gun_audition_component.GunAuditionsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.GunAuditionsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/gun_audition_component.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.gun_audition_component.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.gun_audition_component.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.gun_audition_component.Vehicle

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

### cgf_components.gun_audition_component.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.gun_audition_component.Vehicle", 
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

### cgf_components.gun_audition_component.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components.gun_audition_component.GunAuditionsSystem — DECLARES_METHOD → cgf_components.gun_audition_component.GunAuditionsSystem.onGunAuditionAdded (Runtime class dictionary)
- cgf_components.gun_audition_component.GunAuditionsSystem — DECLARES_METHOD → cgf_components.gun_audition_component.GunAuditionsSystem.update (Runtime class dictionary)
- cgf_components.gun_audition_component.GunAuditionsSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.gun_audition_component.GunAudition — DECLARES_PROPERTY → cgf_components.gun_audition_component.GunAudition.isPlayer (Runtime property descriptor)
- cgf_components.gun_audition_component.GunAudition — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.addModel (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.delModel (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getOptionalDevices (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.reload (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_health (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.show (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_METHOD → cgf_components.gun_audition_component.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.events (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.isScout (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.label (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — DECLARES_PROPERTY → cgf_components.gun_audition_component.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- cgf_components.gun_audition_component.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.gun_audition_component.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.gun_audition_component — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:31Z | runtime_introspection | Read-only REPL inventory: 152 symbols and 152 relationships.
