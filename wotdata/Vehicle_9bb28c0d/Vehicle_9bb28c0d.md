# Vehicle runtime API

- Module: Vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:42Z
- Symbols: 420
- Resources: 0

## Runtime symbols

### Vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 93, 
  "attribute_names": [
    "ASPECT", 
    "ATTACK_REASON", 
    "ATTACK_REASON_INDICES", 
    "AreaDestructibles", 
    "ArenaCameraSystem", 
    "ArmorHitPlacement", 
    "BWEntitiyComponentTracker", 
    "BattleAbilitiesComponent", 
    "BattleReplay", 
    "BigWorld", 
    "CGF", 
    "DEFAULT_GUN_BURST", 
    "DEFAULT_TRACK_HIT_VECTOR", 
    "DamageFromShotDecoder", 
    "DamageZoneType", 
    "DebuffInfo", 
    "DestructiblesCache", 
    "EFFECT_MATERIALS", 
    "EFFECT_MATERIAL_INDEXES_BY_NAMES", 
    "GAME", 
    "GunInfoAssembler", 
    "HIGH_ENERGY_COLLISION_D", 
    "IAppearanceCache", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "ISettingsCore", 
    "ISpecialSoundCtrl", 
    "InstantStatuses", 
    "LOW_ENERGY_COLLISION_D", 
    "List", 
    "Math", 
    "ReprInjector", 
    "SPT_MATKIND", 
    "SegmentCollisionResultExt", 
    "ShakeReason", 
    "ShotDamageComponent", 
    "SoftException", 
    "SoundStartParam", 
    "Statuses", 
    "StubCollisionComponent", 
    "StunInfo", 
    "TRIGGER_TYPE", 
    "TankPartIndexes", 
    "TankPartNames", 
    "TankSoundObjectsIndexes", 
    "TransformComponent", 
    "TriggersManager", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_HIT_EFFECT", 
    "VEHICLE_SIEGE_STATE", 
    "VEHICLE_VIEW_STATE", 
    "Vehicle", 
    "VehicleAppearanceCacheInfo", 
    "VehicleMechanicKeys", 
    "VehiclePickupComponent", 
    "WoT", 
    "_FET", 
    "_Vector4Provider", 
    "_VehicleSpeedProvider", 
    "_g_respawnQueue", 
    "_logVehicle", 
    "_logger", 
    "_stripVehCompDescrIfRoaming", 
    "absolute_import", 
    "avatar_getter", 
    "calcSurfaceMaterialNearPoint", 
    "constants", 
    "createVehicleEvents", 
    "createWheelFilters", 
    "decodeGunAngles", 
    "dependency", 
    "division", 
    "functools", 
    "g_playerEvents", 
    "game_events", 
    "getMatinfo", 
    "getSoundNotifications", 
    "getVehicleDescrMechanicParams", 
    "getVehicleMechanicComponent", 
    "invokeInstantStatusForVehicle", 
    "logging", 
    "math", 
    "namedtuple", 
    "nextTick", 
    "physics_shared", 
    "random", 
    "resolveShotPrefabEffect", 
    "typing", 
    "var_storage", 
    "vehicle_composition", 
    "vehicle_getter", 
    "vehicles", 
    "weakref"
  ]
}

### Vehicle.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "ADAPTATION_HEALTH_RESTORE", 
    "ARTILLERY_EQ", 
    "ARTILLERY_PROTECTION", 
    "ARTILLERY_SECTOR", 
    "BASE_DEFENDER_BONUS", 
    "BATTLESHIP", 
    "BERSERKER", 
    "BLIZZARD_ABILITY", 
    "BOMBERS", 
    "BOMBER_EQ", 
    "BRANDER_RAM", 
    "BUNKER_DESTROYED", 
    "CGF_WORLD", 
    "CLING_BRANDER", 
    "CLING_BRANDER_RAM", 
    "CORRODING_SHOT", 
    "DAMAGE_ZONE", 
    "DART", 
    "DEATH_ZONE", 
    "DESTROYER", 
    "DROWNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FORT_ARTILLERY_EQ", 
    "GAS_ATTACK", 
    "HE_ROCKET", 
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "MANUAL", 
    "MINEFIELD_EQ", 
    "MINEFIELD_ZONE", 
    "MISSILE_DAMAGE", 
    "NONE", 
    "OVERHEAT_EXECUTE", 
    "OVERTURN", 
    "RAGE", 
    "RAM", 
    "RECOVERY", 
    "REDIRECTED_DAMAGE", 
    "SHOT", 
    "SLAVE_BOT_DAMAGED", 
    "SMOKE", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "SPAWNED_BOT_EXPLOSION", 
    "STATIC_DEATH_ZONE", 
    "THUNDER_STRIKE", 
    "ULTIMATE", 
    "VEHICLE_EXPLOSION", 
    "WORLD_COLLISION", 
    "getIndex", 
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ATTACK_REASON", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "attackReason"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ATTACK_REASON", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ArenaCameraSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CameraActivated", 
    "CameraDeactivated", 
    "Reactions", 
    "getCameraTransform", 
    "onCameraAdded", 
    "onCameraRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### Vehicle.ArenaCameraSystem.getCameraTransform

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ArenaCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/arena_camera_manager.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ArenaCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent, transformComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ArenaCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraComponent", 
      "transformComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/arena_camera_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ArenaCameraSystem.onCameraRemoved

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ArenaCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/arena_camera_manager.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ArenaCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ArenaCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/arena_camera_manager.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ArmorHitPlacement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  WHEEL

  REGULAR

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "REGULAR", 
    "WHEEL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicle.ArmorHitPlacement.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ArmorHitPlacement"
}

### Vehicle.BWEntitiyComponentTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.BWEntitiyComponentTracker.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BWEntitiyComponentTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/entity_dyn_components.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.BWEntitiyComponentTracker.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BWEntitiyComponentTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/entity_dyn_components.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.BattleAbilitiesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getEquipmentComp", 
    "_removeHealOverTime", 
    "_removeHealing", 
    "_removeInspire", 
    "refreshBuffEffects", 
    "set_debuff", 
    "set_healOverTime", 
    "set_healing", 
    "set_healingEffect", 
    "set_inspired", 
    "set_inspiringEffect"
  ], 
  "bases": [
    "vehicle_systems.entity_components.VehicleComponent"
  ]
}

### Vehicle.BattleAbilitiesComponent._getEquipmentComp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.BattleAbilitiesComponent._removeHealOverTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.BattleAbilitiesComponent._removeHealing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.BattleAbilitiesComponent._removeInspire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.BattleAbilitiesComponent.refreshBuffEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.BattleAbilitiesComponent.set_debuff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.BattleAbilitiesComponent.set_healOverTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.BattleAbilitiesComponent.set_healing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.BattleAbilitiesComponent.set_healingEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.BattleAbilitiesComponent.set_inspired

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.BattleAbilitiesComponent.set_inspiringEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DamageFromShotDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.DamageFromShotDecoder.collideHitPoint

- Kind: method
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "compIdx", 
      "startPoint", 
      "endPoint", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DamageFromShotDecoder.convertComponentIndex

- Kind: method
- Signature: (compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "compIdx", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Kind: method
- Signature: (cls, collisionRes, compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "collisionRes", 
      "compIdx", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DamageFromShotDecoder.encodeHitPoint

- Kind: method
- Signature: (cls, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "hitPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DamageFromShotDecoder.getPartIndexByNetworkID

- Kind: method
- Signature: (cls, spaceID, networkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "spaceID", 
      "networkID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DamageFromShotDecoder.getPartName

- Kind: method
- Signature: (partIndex, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partIndex", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DamageFromShotDecoder.hasDamaged

- Kind: method
- Signature: (vehicleHitEffectCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleHitEffectCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DamageFromShotDecoder.parseDamageStickerHitPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "hitPoint", 
      "collisions", 
      "segLength"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DamageFromShotDecoder.parseHitPoint

- Kind: method
- Signature: (cls, hitPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "hitPoint", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DamageFromShotDecoder.parseHitPoints

- Kind: method
- Signature: (cls, hitPoints, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "hitPoints", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DamageZoneType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  FIRE_DAMAGE_ZONE

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FIRE_DAMAGE_ZONE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicle.DamageZoneType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.DamageZoneType"
}

### Vehicle.DebuffInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DebuffInfo(duration, animated)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "animated", 
    "duration"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### Vehicle.DebuffInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.DebuffInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DebuffInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DebuffInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "Vehicle.DebuffInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.DebuffInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DebuffInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "Vehicle.DebuffInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### Vehicle.DebuffInfo.animated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.DebuffInfo"
}

### Vehicle.DebuffInfo.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.DebuffInfo"
}

### Vehicle.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### Vehicle.GunInfoAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AccessReactions", 
    "VariableStorageAccess", 
    "_SLOTS", 
    "_isStorageRequired", 
    "assemble", 
    "checkSlotMarker", 
    "update"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

### Vehicle.GunInfoAssembler._isStorageRequired

- Kind: method
- Signature: (typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.GunInfoAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.GunInfoAssembler.assemble

- Kind: method
- Signature: (self, gameObject, slotMarker, queue, varStorageAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.GunInfoAssembler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameObject", 
      "slotMarker", 
      "queue", 
      "varStorageAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.GunInfoAssembler.checkSlotMarker

- Kind: method
- Signature: (self, slotMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.GunInfoAssembler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.GunInfoAssembler.update

- Kind: method
- Signature: (appearance, varName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.GunInfoAssembler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "appearance", 
      "varName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.HIGH_ENERGY_COLLISION_D

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### Vehicle.IAppearanceCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "getAppearance", 
    "loadResources", 
    "removeAppearance", 
    "stopLoading", 
    "unloadResources"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.IAppearanceCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IAppearanceCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IAppearanceCache.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IAppearanceCache", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "needLoad"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IAppearanceCache.loadResources

- Kind: method
- Signature: (self, compactDescr, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IAppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "prereqs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IAppearanceCache.removeAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IAppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "strCD"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IAppearanceCache.stopLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IAppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "strCD"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IAppearanceCache.unloadResources

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IAppearanceCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### Vehicle.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### Vehicle.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.IBattleSessionProvider"
}

### Vehicle.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.IBattleSessionProvider"
}

### Vehicle.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.IBattleSessionProvider"
}

### Vehicle.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.IBattleSessionProvider"
}

### Vehicle.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.IBattleSessionProvider"
}

### Vehicle.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.IBattleSessionProvider"
}

### Vehicle.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ILobbyContext"
}

### Vehicle.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ILobbyContext"
}

### Vehicle.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### Vehicle.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISettingsCore"
}

### Vehicle.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISettingsCore"
}

### Vehicle.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISettingsCore"
}

### Vehicle.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISettingsCore"
}

### Vehicle.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISettingsCore"
}

### Vehicle.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### Vehicle.ISpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISpecialSoundCtrl"
}

### Vehicle.ISpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclePublicInfo", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.ISpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISpecialSoundCtrl"
}

### Vehicle.LOW_ENERGY_COLLISION_D

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### Vehicle.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### Vehicle.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Vehicle.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Vehicle.SPT_MATKIND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LEAVES", 
    "SOLID"
  ], 
  "bases": []
}

### Vehicle.SegmentCollisionResultExt

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SegmentCollisionResultExt(dist, hitAngleCos, matInfo, compName)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compName", 
    "dist", 
    "hitAngleCos", 
    "matInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### Vehicle.SegmentCollisionResultExt._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.SegmentCollisionResultExt", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.SegmentCollisionResultExt._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SegmentCollisionResultExt object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "Vehicle.SegmentCollisionResultExt", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.SegmentCollisionResultExt._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SegmentCollisionResultExt object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "Vehicle.SegmentCollisionResultExt", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### Vehicle.SegmentCollisionResultExt.compName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.SegmentCollisionResultExt"
}

### Vehicle.SegmentCollisionResultExt.dist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.SegmentCollisionResultExt"
}

### Vehicle.SegmentCollisionResultExt.hitAngleCos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.SegmentCollisionResultExt"
}

### Vehicle.SegmentCollisionResultExt.matInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.SegmentCollisionResultExt"
}

### Vehicle.ShakeReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HIT", 
    "HIT_NO_DAMAGE", 
    "OWN_SHOT", 
    "OWN_SHOT_DELAYED", 
    "SPLASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.ShotDamageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### Vehicle.SoundStartParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SoundStartParam(name, value)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### Vehicle.SoundStartParam._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.SoundStartParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.SoundStartParam._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SoundStartParam object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "Vehicle.SoundStartParam", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.SoundStartParam._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SoundStartParam object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "Vehicle.SoundStartParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### Vehicle.SoundStartParam.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.SoundStartParam"
}

### Vehicle.SoundStartParam.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.SoundStartParam"
}

### Vehicle.StubCollisionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_BBOX_DISTANCE", 
    "_BBOX_MAX", 
    "_BBOX_MIN", 
    "_NORMAL", 
    "_SIZE", 
    "collideAllWorld", 
    "collideLocal", 
    "collideLocalPoint", 
    "collideLocalRecursively", 
    "collideShape", 
    "collideWorld", 
    "collideWorldRecursively", 
    "getBoundingBox", 
    "getColliderID", 
    "getParentPartIndex", 
    "getPartGameObject", 
    "getPartName", 
    "getPartTransform", 
    "getPartTransformProvider", 
    "hasAttachment", 
    "maxStaticPartIndex", 
    "partIndices", 
    "setOnAttachmentsUpdated", 
    "spaceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.StubCollisionComponent.collideAllWorld

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.collideLocal

- Kind: method
- Signature: (self, partIndex, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partIndex", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.collideLocalPoint

- Kind: method
- Signature: (self, partIndex, point, maxDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partIndex", 
      "point", 
      "maxDistance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.collideLocalRecursively

- Kind: method
- Signature: (self, partIndex, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partIndex", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.collideShape

- Kind: method
- Signature: (self, partIndex, vertices, extent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partIndex", 
      "vertices", 
      "extent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.collideWorld

- Kind: method
- Signature: (self, partIndex, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partIndex", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.collideWorldRecursively

- Kind: method
- Signature: (self, partIndex, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partIndex", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.getBoundingBox

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.getColliderID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.getParentPartIndex

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.getPartGameObject

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.getPartName

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.getPartTransform

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.getPartTransformProvider

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.hasAttachment

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.maxStaticPartIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StubCollisionComponent"
}

### Vehicle.StubCollisionComponent.partIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StubCollisionComponent"
}

### Vehicle.StubCollisionComponent.setOnAttachmentsUpdated

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StubCollisionComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StubCollisionComponent"
}

### Vehicle.StunInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

StunInfo(startTime, endTime, duration, totalTime)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "duration", 
    "endTime", 
    "startTime", 
    "totalTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### Vehicle.StunInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.StunInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StunInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new StunInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "Vehicle.StunInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.StunInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new StunInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "Vehicle.StunInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### Vehicle.StunInfo.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StunInfo"
}

### Vehicle.StunInfo.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StunInfo"
}

### Vehicle.StunInfo.startTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StunInfo"
}

### Vehicle.StunInfo.totalTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StunInfo"
}

### Vehicle.TRIGGER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.TankPartIndexes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.TankSoundObjectsIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.TransformComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "position", 
    "rotation", 
    "rotationPYR", 
    "rotationYPR", 
    "scale", 
    "transform", 
    "worldPosition", 
    "worldRotation", 
    "worldRotationPYR", 
    "worldRotationYPR", 
    "worldScale", 
    "worldTransform"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicle.TransformComponent.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicle.TransformComponent"
}

### Vehicle.TransformComponent.rotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicle.TransformComponent"
}

### Vehicle.TransformComponent.rotationPYR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicle.TransformComponent"
}

### Vehicle.TransformComponent.rotationYPR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicle.TransformComponent"
}

### Vehicle.TransformComponent.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicle.TransformComponent"
}

### Vehicle.TransformComponent.transform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicle.TransformComponent"
}

### Vehicle.TransformComponent.worldPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.TransformComponent"
}

### Vehicle.TransformComponent.worldRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.TransformComponent"
}

### Vehicle.TransformComponent.worldRotationPYR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.TransformComponent"
}

### Vehicle.TransformComponent.worldRotationYPR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.TransformComponent"
}

### Vehicle.TransformComponent.worldScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.TransformComponent"
}

### Vehicle.TransformComponent.worldTransform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.TransformComponent"
}

### Vehicle.VEHICLE_HIT_EFFECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

### Vehicle.VEHICLE_HIT_EFFECT.getEffectGroup

- Kind: method
- Signature: (cls, hitEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.VEHICLE_HIT_EFFECT", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "hitEffect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.VEHICLE_SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### Vehicle.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.Vehicle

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

### Vehicle.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.Vehicle", 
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

### Vehicle.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.VehicleAppearanceCacheInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleAppearanceCacheInfo(typeDescr, health, isCrewActive, isTurretDetached, outfitCD, forceDynAttachmentLoading, entityGameObject, respawnID)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entityGameObject", 
    "forceDynAttachmentLoading", 
    "health", 
    "isCrewActive", 
    "isTurretDetached", 
    "outfitCD", 
    "respawnID", 
    "typeDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### Vehicle.VehicleAppearanceCacheInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle.VehicleAppearanceCacheInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.VehicleAppearanceCacheInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleAppearanceCacheInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "Vehicle.VehicleAppearanceCacheInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.VehicleAppearanceCacheInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleAppearanceCacheInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "Vehicle.VehicleAppearanceCacheInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### Vehicle.VehicleAppearanceCacheInfo.entityGameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.VehicleAppearanceCacheInfo"
}

### Vehicle.VehicleAppearanceCacheInfo.forceDynAttachmentLoading

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.VehicleAppearanceCacheInfo"
}

### Vehicle.VehicleAppearanceCacheInfo.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.VehicleAppearanceCacheInfo"
}

### Vehicle.VehicleAppearanceCacheInfo.isCrewActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.VehicleAppearanceCacheInfo"
}

### Vehicle.VehicleAppearanceCacheInfo.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.VehicleAppearanceCacheInfo"
}

### Vehicle.VehicleAppearanceCacheInfo.outfitCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.VehicleAppearanceCacheInfo"
}

### Vehicle.VehicleAppearanceCacheInfo.respawnID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.VehicleAppearanceCacheInfo"
}

### Vehicle.VehicleAppearanceCacheInfo.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.VehicleAppearanceCacheInfo"
}

### Vehicle.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.VehiclePickupComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MAX_ANGLE_DEVIATION", 
    "MAX_LIFETIME", 
    "appearance"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle.VehiclePickupComponent.appearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.VehiclePickupComponent"
}

### Vehicle._FET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle._Vector4Provider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_v", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle._Vector4Provider.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle._Vector4Provider"
}

### Vehicle._VehicleSpeedProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehicleSpeedProvider__value", 
    "reset", 
    "set", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Vehicle._VehicleSpeedProvider.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle._VehicleSpeedProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle._VehicleSpeedProvider.set

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Vehicle._VehicleSpeedProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "val"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle._VehicleSpeedProvider.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle._VehicleSpeedProvider"
}

### Vehicle._logVehicle

- Kind: function
- Signature: (logger, msg, vID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "logger", 
      "msg", 
      "vID"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Vehicle._logger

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

### Vehicle._stripVehCompDescrIfRoaming

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Vehicle.calcSurfaceMaterialNearPoint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "point", 
      "normal", 
      "spaceID", 
      "defaultEffectMaterial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "ground"
    ], 
    "filename": "scripts/client/helpers/EffectMaterialCalculation.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.createVehicleEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Vehicle.createWheelFilters

- Kind: function
- Signature: (typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/vehicle_utils.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.decodeGunAngles

- Kind: function
- Signature: (code, pitchLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "code", 
      "pitchLimits"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.g_playerEvents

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

### Vehicle.getMatinfo

- Kind: function
- Signature: (vehicleEntity, partIndex, matKind, isWheeledVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicleEntity", 
      "partIndex", 
      "matKind", 
      "isWheeledVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/vehicle_utils.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.getSoundNotifications

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/avatar_getter.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.getVehicleDescrMechanicParams

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescriptor", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.getVehicleMechanicComponent

- Kind: function
- Signature: (vehicle, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.invokeInstantStatusForVehicle

- Kind: function
- Signature: (vehicle, instantStatusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "instantStatusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/instant_status_helpers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Vehicle.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Vehicle.resolveShotPrefabEffect

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prefabEffIndex", 
      "hitType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/prefab_effects.py", 
    "first_line": 73, 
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

- Vehicle.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.ATTACK_REASON — DECLARES_METHOD → Vehicle.ATTACK_REASON.getIndex (Runtime class dictionary)
- Vehicle.ATTACK_REASON — DECLARES_METHOD → Vehicle.ATTACK_REASON.getValue (Runtime class dictionary)
- Vehicle.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.ArenaCameraSystem — DECLARES_METHOD → Vehicle.ArenaCameraSystem.getCameraTransform (Runtime class dictionary)
- Vehicle.ArenaCameraSystem — DECLARES_METHOD → Vehicle.ArenaCameraSystem.onCameraAdded (Runtime class dictionary)
- Vehicle.ArenaCameraSystem — DECLARES_METHOD → Vehicle.ArenaCameraSystem.onCameraRemoved (Runtime class dictionary)
- Vehicle.ArenaCameraSystem — DECLARES_METHOD → Vehicle.ArenaCameraSystem.update (Runtime class dictionary)
- Vehicle.ArenaCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- Vehicle.ArmorHitPlacement — DECLARES_PROPERTY → Vehicle.ArmorHitPlacement.name (Runtime property descriptor)
- Vehicle.ArmorHitPlacement — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicle.BWEntitiyComponentTracker — DECLARES_METHOD → Vehicle.BWEntitiyComponentTracker.onDynamicComponentCreated (Runtime class dictionary)
- Vehicle.BWEntitiyComponentTracker — DECLARES_METHOD → Vehicle.BWEntitiyComponentTracker.onDynamicComponentDestroyed (Runtime class dictionary)
- Vehicle.BWEntitiyComponentTracker — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.BattleAbilitiesComponent — DECLARES_METHOD → Vehicle.BattleAbilitiesComponent._getEquipmentComp (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent — DECLARES_METHOD → Vehicle.BattleAbilitiesComponent._removeHealOverTime (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent — DECLARES_METHOD → Vehicle.BattleAbilitiesComponent._removeHealing (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent — DECLARES_METHOD → Vehicle.BattleAbilitiesComponent._removeInspire (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent — DECLARES_METHOD → Vehicle.BattleAbilitiesComponent.refreshBuffEffects (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent — DECLARES_METHOD → Vehicle.BattleAbilitiesComponent.set_debuff (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent — DECLARES_METHOD → Vehicle.BattleAbilitiesComponent.set_healOverTime (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent — DECLARES_METHOD → Vehicle.BattleAbilitiesComponent.set_healing (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent — DECLARES_METHOD → Vehicle.BattleAbilitiesComponent.set_healingEffect (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent — DECLARES_METHOD → Vehicle.BattleAbilitiesComponent.set_inspired (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent — DECLARES_METHOD → Vehicle.BattleAbilitiesComponent.set_inspiringEffect (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent — INHERITS → vehicle_systems.entity_components.VehicleComponent (Runtime class __bases__)
- Vehicle.DamageFromShotDecoder — DECLARES_METHOD → Vehicle.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder — DECLARES_METHOD → Vehicle.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder — DECLARES_METHOD → Vehicle.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder — DECLARES_METHOD → Vehicle.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder — DECLARES_METHOD → Vehicle.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder — DECLARES_METHOD → Vehicle.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder — DECLARES_METHOD → Vehicle.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder — DECLARES_METHOD → Vehicle.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder — DECLARES_METHOD → Vehicle.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder — DECLARES_METHOD → Vehicle.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder — DECLARES_METHOD → Vehicle.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.DamageZoneType — DECLARES_PROPERTY → Vehicle.DamageZoneType.name (Runtime property descriptor)
- Vehicle.DamageZoneType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicle.DebuffInfo — DECLARES_METHOD → Vehicle.DebuffInfo._asdict (Runtime class dictionary)
- Vehicle.DebuffInfo — DECLARES_METHOD → Vehicle.DebuffInfo._make (Runtime class dictionary)
- Vehicle.DebuffInfo — DECLARES_METHOD → Vehicle.DebuffInfo._replace (Runtime class dictionary)
- Vehicle.DebuffInfo — DECLARES_PROPERTY → Vehicle.DebuffInfo.animated (Runtime property descriptor)
- Vehicle.DebuffInfo — DECLARES_PROPERTY → Vehicle.DebuffInfo.duration (Runtime property descriptor)
- Vehicle.DebuffInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- Vehicle.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- Vehicle.GunInfoAssembler — DECLARES_METHOD → Vehicle.GunInfoAssembler._isStorageRequired (Runtime class dictionary)
- Vehicle.GunInfoAssembler — DECLARES_METHOD → Vehicle.GunInfoAssembler.assemble (Runtime class dictionary)
- Vehicle.GunInfoAssembler — DECLARES_METHOD → Vehicle.GunInfoAssembler.checkSlotMarker (Runtime class dictionary)
- Vehicle.GunInfoAssembler — DECLARES_METHOD → Vehicle.GunInfoAssembler.update (Runtime class dictionary)
- Vehicle.GunInfoAssembler — INHERITS → vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- Vehicle.IAppearanceCache — DECLARES_METHOD → Vehicle.IAppearanceCache.clear (Runtime class dictionary)
- Vehicle.IAppearanceCache — DECLARES_METHOD → Vehicle.IAppearanceCache.getAppearance (Runtime class dictionary)
- Vehicle.IAppearanceCache — DECLARES_METHOD → Vehicle.IAppearanceCache.loadResources (Runtime class dictionary)
- Vehicle.IAppearanceCache — DECLARES_METHOD → Vehicle.IAppearanceCache.removeAppearance (Runtime class dictionary)
- Vehicle.IAppearanceCache — DECLARES_METHOD → Vehicle.IAppearanceCache.stopLoading (Runtime class dictionary)
- Vehicle.IAppearanceCache — DECLARES_METHOD → Vehicle.IAppearanceCache.unloadResources (Runtime class dictionary)
- Vehicle.IAppearanceCache — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.exit (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.getCtx (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.start (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.stop (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_METHOD → Vehicle.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- Vehicle.IBattleSessionProvider — DECLARES_PROPERTY → Vehicle.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- Vehicle.IBattleSessionProvider — DECLARES_PROPERTY → Vehicle.IBattleSessionProvider.battleCache (Runtime property descriptor)
- Vehicle.IBattleSessionProvider — DECLARES_PROPERTY → Vehicle.IBattleSessionProvider.dynamic (Runtime property descriptor)
- Vehicle.IBattleSessionProvider — DECLARES_PROPERTY → Vehicle.IBattleSessionProvider.invitations (Runtime property descriptor)
- Vehicle.IBattleSessionProvider — DECLARES_PROPERTY → Vehicle.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- Vehicle.IBattleSessionProvider — DECLARES_PROPERTY → Vehicle.IBattleSessionProvider.shared (Runtime property descriptor)
- Vehicle.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.clear (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.getBattlesCount (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.getCredentials (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.getGuiCtx (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.getPeripheryName (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.getRegionCode (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.getServerSettings (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.isAccountComplete (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.setAccountComplete (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.setCredentials (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.setServerSettings (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.update (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_METHOD → Vehicle.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- Vehicle.ILobbyContext — DECLARES_PROPERTY → Vehicle.ILobbyContext.collectUiStats (Runtime property descriptor)
- Vehicle.ILobbyContext — DECLARES_PROPERTY → Vehicle.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- Vehicle.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.applySetting (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.applySettings (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.applyStorages (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.clear (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.clearStorages (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.confirmChanges (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.fini (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.getApplyMethod (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.getSetting (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.init (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.isSettingChanged (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.packSettings (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.previewSetting (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.revertSettings (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_METHOD → Vehicle.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- Vehicle.ISettingsCore — DECLARES_PROPERTY → Vehicle.ISettingsCore.interfaceScale (Runtime property descriptor)
- Vehicle.ISettingsCore — DECLARES_PROPERTY → Vehicle.ISettingsCore.isReady (Runtime property descriptor)
- Vehicle.ISettingsCore — DECLARES_PROPERTY → Vehicle.ISettingsCore.options (Runtime property descriptor)
- Vehicle.ISettingsCore — DECLARES_PROPERTY → Vehicle.ISettingsCore.serverSettings (Runtime property descriptor)
- Vehicle.ISettingsCore — DECLARES_PROPERTY → Vehicle.ISettingsCore.storages (Runtime property descriptor)
- Vehicle.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.ISpecialSoundCtrl — DECLARES_METHOD → Vehicle.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- Vehicle.ISpecialSoundCtrl — DECLARES_METHOD → Vehicle.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- Vehicle.ISpecialSoundCtrl — DECLARES_METHOD → Vehicle.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- Vehicle.ISpecialSoundCtrl — DECLARES_METHOD → Vehicle.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- Vehicle.ISpecialSoundCtrl — DECLARES_PROPERTY → Vehicle.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- Vehicle.ISpecialSoundCtrl — DECLARES_PROPERTY → Vehicle.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- Vehicle.ISpecialSoundCtrl — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- Vehicle.List — INHERITS → __builtin__.list (Runtime class __bases__)
- Vehicle.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- Vehicle.ReprInjector — DECLARES_METHOD → Vehicle.ReprInjector.simple (Runtime class dictionary)
- Vehicle.ReprInjector — DECLARES_METHOD → Vehicle.ReprInjector.withParent (Runtime class dictionary)
- Vehicle.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.SegmentCollisionResultExt — DECLARES_METHOD → Vehicle.SegmentCollisionResultExt._asdict (Runtime class dictionary)
- Vehicle.SegmentCollisionResultExt — DECLARES_METHOD → Vehicle.SegmentCollisionResultExt._make (Runtime class dictionary)
- Vehicle.SegmentCollisionResultExt — DECLARES_METHOD → Vehicle.SegmentCollisionResultExt._replace (Runtime class dictionary)
- Vehicle.SegmentCollisionResultExt — DECLARES_PROPERTY → Vehicle.SegmentCollisionResultExt.compName (Runtime property descriptor)
- Vehicle.SegmentCollisionResultExt — DECLARES_PROPERTY → Vehicle.SegmentCollisionResultExt.dist (Runtime property descriptor)
- Vehicle.SegmentCollisionResultExt — DECLARES_PROPERTY → Vehicle.SegmentCollisionResultExt.hitAngleCos (Runtime property descriptor)
- Vehicle.SegmentCollisionResultExt — DECLARES_PROPERTY → Vehicle.SegmentCollisionResultExt.matInfo (Runtime property descriptor)
- Vehicle.SegmentCollisionResultExt — INHERITS → __builtin__.tuple (Runtime class __bases__)
- Vehicle.ShakeReason — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.ShotDamageComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- Vehicle.SoundStartParam — DECLARES_METHOD → Vehicle.SoundStartParam._asdict (Runtime class dictionary)
- Vehicle.SoundStartParam — DECLARES_METHOD → Vehicle.SoundStartParam._make (Runtime class dictionary)
- Vehicle.SoundStartParam — DECLARES_METHOD → Vehicle.SoundStartParam._replace (Runtime class dictionary)
- Vehicle.SoundStartParam — DECLARES_PROPERTY → Vehicle.SoundStartParam.name (Runtime property descriptor)
- Vehicle.SoundStartParam — DECLARES_PROPERTY → Vehicle.SoundStartParam.value (Runtime property descriptor)
- Vehicle.SoundStartParam — INHERITS → __builtin__.tuple (Runtime class __bases__)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.collideAllWorld (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.collideLocal (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.collideLocalPoint (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.collideLocalRecursively (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.collideShape (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.collideWorld (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.collideWorldRecursively (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.getBoundingBox (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.getColliderID (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.getParentPartIndex (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.getPartGameObject (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.getPartName (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.getPartTransform (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.getPartTransformProvider (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.hasAttachment (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_METHOD → Vehicle.StubCollisionComponent.setOnAttachmentsUpdated (Runtime class dictionary)
- Vehicle.StubCollisionComponent — DECLARES_PROPERTY → Vehicle.StubCollisionComponent.maxStaticPartIndex (Runtime property descriptor)
- Vehicle.StubCollisionComponent — DECLARES_PROPERTY → Vehicle.StubCollisionComponent.partIndices (Runtime property descriptor)
- Vehicle.StubCollisionComponent — DECLARES_PROPERTY → Vehicle.StubCollisionComponent.spaceID (Runtime property descriptor)
- Vehicle.StubCollisionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.StunInfo — DECLARES_METHOD → Vehicle.StunInfo._asdict (Runtime class dictionary)
- Vehicle.StunInfo — DECLARES_METHOD → Vehicle.StunInfo._make (Runtime class dictionary)
- Vehicle.StunInfo — DECLARES_METHOD → Vehicle.StunInfo._replace (Runtime class dictionary)
- Vehicle.StunInfo — DECLARES_PROPERTY → Vehicle.StunInfo.duration (Runtime property descriptor)
- Vehicle.StunInfo — DECLARES_PROPERTY → Vehicle.StunInfo.endTime (Runtime property descriptor)
- Vehicle.StunInfo — DECLARES_PROPERTY → Vehicle.StunInfo.startTime (Runtime property descriptor)
- Vehicle.StunInfo — DECLARES_PROPERTY → Vehicle.StunInfo.totalTime (Runtime property descriptor)
- Vehicle.StunInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- Vehicle.TRIGGER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.TankPartIndexes — DECLARES_METHOD → Vehicle.TankPartIndexes.getName (Runtime class dictionary)
- Vehicle.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.TankPartNames — DECLARES_METHOD → Vehicle.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- Vehicle.TankPartNames — DECLARES_METHOD → Vehicle.TankPartNames.getIdx (Runtime class dictionary)
- Vehicle.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.TankSoundObjectsIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.TransformComponent — DECLARES_PROPERTY → Vehicle.TransformComponent.position (Runtime property descriptor)
- Vehicle.TransformComponent — DECLARES_PROPERTY → Vehicle.TransformComponent.rotation (Runtime property descriptor)
- Vehicle.TransformComponent — DECLARES_PROPERTY → Vehicle.TransformComponent.rotationPYR (Runtime property descriptor)
- Vehicle.TransformComponent — DECLARES_PROPERTY → Vehicle.TransformComponent.rotationYPR (Runtime property descriptor)
- Vehicle.TransformComponent — DECLARES_PROPERTY → Vehicle.TransformComponent.scale (Runtime property descriptor)
- Vehicle.TransformComponent — DECLARES_PROPERTY → Vehicle.TransformComponent.transform (Runtime property descriptor)
- Vehicle.TransformComponent — DECLARES_PROPERTY → Vehicle.TransformComponent.worldPosition (Runtime property descriptor)
- Vehicle.TransformComponent — DECLARES_PROPERTY → Vehicle.TransformComponent.worldRotation (Runtime property descriptor)
- Vehicle.TransformComponent — DECLARES_PROPERTY → Vehicle.TransformComponent.worldRotationPYR (Runtime property descriptor)
- Vehicle.TransformComponent — DECLARES_PROPERTY → Vehicle.TransformComponent.worldRotationYPR (Runtime property descriptor)
- Vehicle.TransformComponent — DECLARES_PROPERTY → Vehicle.TransformComponent.worldScale (Runtime property descriptor)
- Vehicle.TransformComponent — DECLARES_PROPERTY → Vehicle.TransformComponent.worldTransform (Runtime property descriptor)
- Vehicle.TransformComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicle.VEHICLE_HIT_EFFECT — DECLARES_METHOD → Vehicle.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- Vehicle.VEHICLE_SIEGE_STATE — DECLARES_METHOD → Vehicle.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- Vehicle.VEHICLE_SIEGE_STATE — DECLARES_METHOD → Vehicle.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- Vehicle.VEHICLE_SIEGE_STATE — DECLARES_METHOD → Vehicle.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- Vehicle.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.VehicleAppearanceCacheInfo — DECLARES_METHOD → Vehicle.VehicleAppearanceCacheInfo._asdict (Runtime class dictionary)
- Vehicle.VehicleAppearanceCacheInfo — DECLARES_METHOD → Vehicle.VehicleAppearanceCacheInfo._make (Runtime class dictionary)
- Vehicle.VehicleAppearanceCacheInfo — DECLARES_METHOD → Vehicle.VehicleAppearanceCacheInfo._replace (Runtime class dictionary)
- Vehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → Vehicle.VehicleAppearanceCacheInfo.entityGameObject (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → Vehicle.VehicleAppearanceCacheInfo.forceDynAttachmentLoading (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → Vehicle.VehicleAppearanceCacheInfo.health (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → Vehicle.VehicleAppearanceCacheInfo.isCrewActive (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → Vehicle.VehicleAppearanceCacheInfo.isTurretDetached (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → Vehicle.VehicleAppearanceCacheInfo.outfitCD (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → Vehicle.VehicleAppearanceCacheInfo.respawnID (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → Vehicle.VehicleAppearanceCacheInfo.typeDescr (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- Vehicle.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.VehiclePickupComponent — DECLARES_PROPERTY → Vehicle.VehiclePickupComponent.appearance (Runtime property descriptor)
- Vehicle.VehiclePickupComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.addCameraCollider (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.addModel (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.collideSegmentExt (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.delModel (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.drawEdge (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getAimParams (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getBounds (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getDescr (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getExtraHitPoint (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getGunBurstParams (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getMasterVehID (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getMatinfo (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getOptionalDevices (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getServerGunAngles (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getSpeed (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getStunInfo (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.getVseContextInstance (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.isAlive (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.isOnFire (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onArenaDestroyed (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onDestroy (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onEnterWorld (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onExtraHitted (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onHealthChanged (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onLeaveWorld (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onPushed (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onStaticCollision (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.onVehiclePickup (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.refreshNationalVoice (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.reload (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.removeCameraCollider (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.removeEdge (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.resetProperties (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.respawnVehicle (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_burnoutLevel (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_damageStickers (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_disabledSwitches (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_dotEffect (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_engineMode (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_enhancements (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_health (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_isCrewActive (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_isHidden (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_isStrafing (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_perks (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_publicInfo (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_remoteCamera (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_setups (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_setupsIndexes (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_siegeState (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_steeringAngles (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_stunInfo (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_vehPostProgression (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_wheelsScroll (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.set_wheelsState (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.show (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.showCollisionEffect (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.showDamageFromShot (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.showRammingEffect (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.showShooting (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.showSplashHitEffect (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.startGUIVisual (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.startVisual (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.stopGUIVisual (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.stopVisual (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.turnoffThrottle (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.updateLaserSight (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.updateStunInfo (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_METHOD → Vehicle.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.activeGunIndexes (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.battleModifiers (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.dualGunIndex (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.events (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.hasMovingFlags (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.hasSpeedometer (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.isEnteringWorld (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.isMainMultiGun (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.isPlayerTeam (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.isScout (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.isTurretDetached (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.isWheeledTech (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.label (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.maxHealth (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.speedInfo (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.twinGunIndexes (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.typeCompDescr (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- Vehicle.Vehicle — DECLARES_PROPERTY → Vehicle.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- Vehicle.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Vehicle.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- Vehicle.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- Vehicle._FET — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle._Vector4Provider — DECLARES_PROPERTY → Vehicle._Vector4Provider.value (Runtime property descriptor)
- Vehicle._Vector4Provider — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle._VehicleSpeedProvider — DECLARES_METHOD → Vehicle._VehicleSpeedProvider.reset (Runtime class dictionary)
- Vehicle._VehicleSpeedProvider — DECLARES_METHOD → Vehicle._VehicleSpeedProvider.set (Runtime class dictionary)
- Vehicle._VehicleSpeedProvider — DECLARES_PROPERTY → Vehicle._VehicleSpeedProvider.value (Runtime property descriptor)
- Vehicle._VehicleSpeedProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- Vehicle — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- Vehicle — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- Vehicle — IMPORTS → AreaDestructibles (Runtime module namespace reference)
- Vehicle — IMPORTS → BattleReplay (Runtime module namespace reference)
- Vehicle — IMPORTS → BigWorld (Runtime module namespace reference)
- Vehicle — IMPORTS → CGF (Runtime module namespace reference)
- Vehicle — IMPORTS → DestructiblesCache (Runtime module namespace reference)
- Vehicle — IMPORTS → InstantStatuses (Runtime module namespace reference)
- Vehicle — IMPORTS → Math (Runtime module namespace reference)
- Vehicle — IMPORTS → Statuses (Runtime module namespace reference)
- Vehicle — IMPORTS → TriggersManager (Runtime module namespace reference)
- Vehicle — IMPORTS → WoT (Runtime module namespace reference)
- Vehicle — IMPORTS → cgf_modules.game_events (Runtime module namespace reference)
- Vehicle — IMPORTS → constants (Runtime module namespace reference)
- Vehicle — IMPORTS → functools (Runtime module namespace reference)
- Vehicle — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- Vehicle — IMPORTS → gui.battle_control.vehicle_getter (Runtime module namespace reference)
- Vehicle — IMPORTS → helpers.dependency (Runtime module namespace reference)
- Vehicle — IMPORTS → items.vehicles (Runtime module namespace reference)
- Vehicle — IMPORTS → logging (Runtime module namespace reference)
- Vehicle — IMPORTS → math (Runtime module namespace reference)
- Vehicle — IMPORTS → physics_shared (Runtime module namespace reference)
- Vehicle — IMPORTS → random (Runtime module namespace reference)
- Vehicle — IMPORTS → typing (Runtime module namespace reference)
- Vehicle — IMPORTS → vehicle_systems.components.vehicle_variable_storage (Runtime module namespace reference)
- Vehicle — IMPORTS → vehicle_systems.vehicle_composition (Runtime module namespace reference)
- Vehicle — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:42Z | runtime_introspection | Read-only REPL inventory: 420 symbols and 428 relationships.
