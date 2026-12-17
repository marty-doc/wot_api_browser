# items.vehicle_items runtime API

- Module: items.vehicle_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:42Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### items.vehicle_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "ATTACK_REASON", 
    "BasicItem", 
    "CHASSIS_ITEM_TYPE", 
    "Chassis", 
    "Dict", 
    "Engine", 
    "FORCE_FINITE_SHELL_TAG", 
    "FuelTank", 
    "Gun", 
    "Hull", 
    "INFINITE_SHELL_TAG", 
    "ITEM_TYPES", 
    "ITEM_TYPE_NAMES", 
    "InstallableItem", 
    "List", 
    "Math", 
    "NamedTuple", 
    "Optional", 
    "Radio", 
    "RandomizationType", 
    "ReflectionMetaclass", 
    "SHELL_MECHANICS_TYPE", 
    "SHELL_TYPES", 
    "SHELL_TYPES_INDICES", 
    "Sequence", 
    "Shell", 
    "SoftException", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Turret", 
    "Type", 
    "Union", 
    "VEHICLE_ITEM_STATUS", 
    "VehicleItem", 
    "_ShallowCopyWrapper", 
    "_TYPE_ID_TO_CLASS", 
    "absolute_import", 
    "add_shallow_copy", 
    "chassis_components", 
    "component_constants", 
    "createChassis", 
    "createEngine", 
    "createFuelTank", 
    "createGun", 
    "createInstallableItem", 
    "createRadio", 
    "createShell", 
    "createTurret", 
    "functools", 
    "gun_components", 
    "makeIntCompactDescrByID", 
    "nations", 
    "shared_components", 
    "shell_components", 
    "sound_components", 
    "typing", 
    "viewvalues", 
    "with_metaclass"
  ]
}

### items.vehicle_items.ATTACK_REASON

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

### items.vehicle_items.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.ATTACK_REASON", 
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

### items.vehicle_items.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.ATTACK_REASON", 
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

### items.vehicle_items.BasicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_getDescription", 
    "compactDescr", 
    "copy", 
    "description", 
    "i18n", 
    "id", 
    "itemTypeName", 
    "longDescriptionSpecial", 
    "name", 
    "shortDescriptionSpecial", 
    "shortUserString", 
    "tags", 
    "typeID", 
    "userString"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

### items.vehicle_items.BasicItem._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.BasicItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/basic_item.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_items.BasicItem.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.BasicItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/basic_item.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_items.BasicItem.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.BasicItem"
}

### items.vehicle_items.BasicItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.BasicItem"
}

### items.vehicle_items.BasicItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.BasicItem"
}

### items.vehicle_items.BasicItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.BasicItem"
}

### items.vehicle_items.BasicItem.shortUserString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.BasicItem"
}

### items.vehicle_items.BasicItem.userString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.BasicItem"
}

### items.vehicle_items.CHASSIS_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MONOLITHIC", 
    "SEPARATE", 
    "TRACK_WITHIN_TRACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicle_items.Chassis

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "AODecals", 
    "_chassisType", 
    "bboxManager", 
    "brakeForce", 
    "bulkHealthFactor", 
    "carryingTriangles", 
    "chassisLodDistance", 
    "chassisType", 
    "copy", 
    "customEffects", 
    "customizableVehicleAreas", 
    "drivingWheelsSizes", 
    "effects", 
    "generalWheelsAnimatorConfig", 
    "groundNodes", 
    "hullAimingSound", 
    "hullPosition", 
    "isTrackWithinTrack", 
    "leveredSuspension", 
    "minPlaneNormalY", 
    "navmeshGirth", 
    "objectSlots", 
    "physicalTracks", 
    "prefabs", 
    "rotationIsAroundCenter", 
    "rotationSpeed", 
    "rotationSpeedLimit", 
    "shotDispersionFactors", 
    "slotPrefabs", 
    "specificFriction", 
    "splineDesc", 
    "suspensionSpringsLength", 
    "terrainResistance", 
    "topRightCarryingPoint", 
    "totalBBox", 
    "traces", 
    "trackNodes", 
    "trackPairs", 
    "trackSplineParams", 
    "tracks", 
    "wheelHealthParams", 
    "wheels", 
    "wheelsArmor"
  ], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

### items.vehicle_items.Chassis.chassisType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Chassis"
}

### items.vehicle_items.Chassis.copy

- Kind: method
- Signature: (source, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.Chassis", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "source"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicle_items.Chassis.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Chassis"
}

### items.vehicle_items.Chassis.totalBBox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Chassis"
}

### items.vehicle_items.Dict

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
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### items.vehicle_items.Engine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "copy", 
    "fireStartingChance", 
    "minFireStartingDamage", 
    "power", 
    "rpm_max", 
    "rpm_min"
  ], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

### items.vehicle_items.Engine.copy

- Kind: method
- Signature: (source, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.Engine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "source"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicle_items.FORCE_FINITE_SHELL_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicle_items.FuelTank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

### items.vehicle_items.Gun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "aimingTime", 
    "animateEmblemSlots", 
    "autoShoot", 
    "autoreload", 
    "autoreloadHasBoost", 
    "burst", 
    "clip", 
    "controllableReload", 
    "copy", 
    "customizableVehicleAreas", 
    "drivenJoints", 
    "dualAccuracy", 
    "dualGun", 
    "edgeByVisualModel", 
    "effects", 
    "effectsCaliber", 
    "forcedReloadTime", 
    "hasClip", 
    "impulse", 
    "invisibilityFactorAtShot", 
    "isDamageMutable", 
    "maxAmmo", 
    "mechanicsParams", 
    "multiGun", 
    "multiGunState", 
    "muzzleBrake", 
    "objectSlots", 
    "pitchLimits", 
    "prefabBased", 
    "prefabEffects", 
    "prefabs", 
    "recoil", 
    "reloadEffect", 
    "reloadTime", 
    "rotationSpeed", 
    "secondaryGunID", 
    "shootImpulses", 
    "shotDispersionAngle", 
    "shotDispersionFactors", 
    "shotOffset", 
    "shots", 
    "slotPrefabs", 
    "staticPitch", 
    "staticTurretYaw", 
    "turretYawLimits", 
    "twinGun"
  ], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

### items.vehicle_items.Gun.copy

- Kind: method
- Signature: (source, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.Gun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "source"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicle_items.Gun.hasClip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Gun"
}

### items.vehicle_items.Gun.multiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Gun"
}

### items.vehicle_items.Gun.prefabBased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Gun"
}

### items.vehicle_items.Hull

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AODecals", 
    "ammoBayHealth", 
    "armorHomogenization", 
    "burnoutAnimation", 
    "camouflage", 
    "copy", 
    "customEffects", 
    "customizableVehicleAreas", 
    "emblemSlots", 
    "fakeTurrets", 
    "hangarShadowTexture", 
    "hitTester", 
    "hitTesterManager", 
    "materials", 
    "maxHealth", 
    "models", 
    "modelsSets", 
    "objectSlots", 
    "prefabs", 
    "primaryArmor", 
    "slotPrefabs", 
    "slotsAnchors", 
    "swinging", 
    "turretHardPoints", 
    "turretPitches", 
    "turretPositions", 
    "variantMatch", 
    "variantName", 
    "weight"
  ], 
  "bases": [
    "items.basic_item.BasicItem"
  ]
}

### items.vehicle_items.Hull.copy

- Kind: method
- Signature: (source, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.Hull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "source"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicle_items.Hull.hitTester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Hull"
}

### items.vehicle_items.INFINITE_SHELL_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicle_items.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### items.vehicle_items.InstallableItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "armorHomogenization", 
    "camouflage", 
    "chanceToHit", 
    "copy", 
    "emblemSlots", 
    "healthBurnPerSec", 
    "healthParams", 
    "healthRegenPerSec", 
    "hitTester", 
    "hitTesterManager", 
    "hysteresisHealth", 
    "materials", 
    "maxHealth", 
    "maxRegenHealth", 
    "maxRepairCost", 
    "models", 
    "modelsSets", 
    "repairCost", 
    "repairSpeedLimiter", 
    "repairTime", 
    "slotsAnchors", 
    "sounds", 
    "unlocks", 
    "weight"
  ], 
  "bases": [
    "items.vehicle_items.VehicleItem"
  ]
}

### items.vehicle_items.InstallableItem.chanceToHit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

### items.vehicle_items.InstallableItem.copy

- Kind: method
- Signature: (source, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.InstallableItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "source"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicle_items.InstallableItem.healthBurnPerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

### items.vehicle_items.InstallableItem.healthRegenPerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

### items.vehicle_items.InstallableItem.hitTester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

### items.vehicle_items.InstallableItem.hysteresisHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

### items.vehicle_items.InstallableItem.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

### items.vehicle_items.InstallableItem.maxRegenHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

### items.vehicle_items.InstallableItem.maxRepairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

### items.vehicle_items.InstallableItem.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

### items.vehicle_items.InstallableItem.repairSpeedLimiter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

### items.vehicle_items.InstallableItem.repairTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.InstallableItem"
}

### items.vehicle_items.List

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

### items.vehicle_items.NamedTuple

- Kind: function
- Signature: (typename, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typename", 
      "fields"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_items.Radio

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "copy", 
    "distance", 
    "radarCooldown", 
    "radarRadius"
  ], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

### items.vehicle_items.Radio.copy

- Kind: method
- Signature: (source, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.Radio", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "source"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicle_items.RandomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "NORMAL", 
    "UNIFORM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicle_items.ReflectionMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicle_items.SHELL_MECHANICS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LEGACY", 
    "MODERN", 
    "NON_PIERCING_DAMAGE"
  ], 
  "bases": []
}

### items.vehicle_items.SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicle_items.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Sequence", 
    "_abcoll.Sized", 
    "typing.Iterable", 
    "typing.Container"
  ]
}

### items.vehicle_items.Shell

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "armorDamage", 
    "caliber", 
    "chanceToHitByProjectileModifier", 
    "checkMechanics", 
    "checkType", 
    "damageRandomization", 
    "damageRandomizationType", 
    "deviceDamage", 
    "dynamicEffectsIndexes", 
    "effectsCaliber", 
    "effectsIndex", 
    "hasStun", 
    "icon", 
    "iconName", 
    "isArmorPercingType", 
    "isDamageMutable", 
    "isForceFinite", 
    "isForceTracer", 
    "isGold", 
    "isInfinite", 
    "isModernHE", 
    "isPiercingDistanceDependent", 
    "isTracer", 
    "kind", 
    "kindIdx", 
    "maxDistance", 
    "obstaclesDamage", 
    "obstaclesPowerReduction", 
    "piercingPowerRandomization", 
    "piercingPowerRandomizationType", 
    "prefabEffectsIndex", 
    "prereqEffectIndexes", 
    "secondaryAttackReason", 
    "stun", 
    "type"
  ], 
  "bases": [
    "items.basic_item.BasicItem"
  ]
}

### items.vehicle_items.Shell.checkMechanics

- Kind: method
- Signature: (self, *mechanics)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.Shell", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.vehicle_items.Shell.checkType

- Kind: method
- Signature: (self, *types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.Shell", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.vehicle_items.Shell.hasStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

### items.vehicle_items.Shell.isArmorPercingType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

### items.vehicle_items.Shell.isForceFinite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

### items.vehicle_items.Shell.isInfinite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

### items.vehicle_items.Shell.isModernHE

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

### items.vehicle_items.Shell.isPiercingDistanceDependent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

### items.vehicle_items.Shell.kind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

### items.vehicle_items.Shell.kindIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

### items.vehicle_items.Shell.prereqEffectIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Shell"
}

### items.vehicle_items.SoftException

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

### items.vehicle_items.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.vehicle_items.Tuple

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
    "__builtin__.tuple"
  ]
}

### items.vehicle_items.Turret

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AODecals", 
    "ceilless", 
    "circularVisionRadius", 
    "copy", 
    "customizableVehicleAreas", 
    "gunJointPitch", 
    "gunPosition", 
    "guns", 
    "invisibilityFactor", 
    "isGunCarriage", 
    "multiGun", 
    "objectSlots", 
    "physicsShape", 
    "prefabs", 
    "primaryArmor", 
    "rotationSpeed", 
    "secondaryGuns", 
    "showEmblemsOnGun", 
    "slotPrefabs", 
    "surveyingDeviceHealth", 
    "turretDetachmentEffects", 
    "turretRotatorHealth", 
    "turretRotatorSoundGear", 
    "turretRotatorSoundManual"
  ], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

### items.vehicle_items.Turret.copy

- Kind: method
- Signature: (source, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.Turret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "source"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicle_items.Turret.isGunCarriage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_items.Turret"
}

### items.vehicle_items.Type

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
    "typing.Generic"
  ]
}

### items.vehicle_items.VEHICLE_ITEM_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EMPTY", 
    "LOCAL", 
    "SHARED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicle_items.VehicleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "copy", 
    "level", 
    "status"
  ], 
  "bases": [
    "items.basic_item.BasicItem"
  ]
}

### items.vehicle_items.VehicleItem.copy

- Kind: method
- Signature: (source, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_items.VehicleItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "source"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicle_items._ShallowCopyWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_ShallowCopyWrapper__exclude"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicle_items.add_shallow_copy

- Kind: function
- Signature: (*exclude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.vehicle_items.createChassis

- Kind: function
- Signature: (nationID, componentID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "componentID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_items.createEngine

- Kind: function
- Signature: (nationID, componentID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "componentID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_items.createFuelTank

- Kind: function
- Signature: (nationID, componentID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "componentID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_items.createGun

- Kind: function
- Signature: (nationID, componentID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "componentID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_items.createInstallableItem

- Kind: function
- Signature: (itemTypeID, nationID, itemID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "itemTypeID", 
      "nationID", 
      "itemID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_items.createRadio

- Kind: function
- Signature: (nationID, componentID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "componentID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_items.createShell

- Kind: function
- Signature: (nationID, componentID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "componentID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_items.createTurret

- Kind: function
- Signature: (nationID, componentID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "componentID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_items.makeIntCompactDescrByID

- Kind: function
- Signature: (itemTypeName, nationID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemTypeName", 
      "nationID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_items.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.vehicle_items.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.vehicle_items.ATTACK_REASON — DECLARES_METHOD → items.vehicle_items.ATTACK_REASON.getIndex (Runtime class dictionary)
- items.vehicle_items.ATTACK_REASON — DECLARES_METHOD → items.vehicle_items.ATTACK_REASON.getValue (Runtime class dictionary)
- items.vehicle_items.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicle_items.BasicItem — DECLARES_METHOD → items.vehicle_items.BasicItem._getDescription (Runtime class dictionary)
- items.vehicle_items.BasicItem — DECLARES_METHOD → items.vehicle_items.BasicItem.copy (Runtime class dictionary)
- items.vehicle_items.BasicItem — DECLARES_PROPERTY → items.vehicle_items.BasicItem.description (Runtime property descriptor)
- items.vehicle_items.BasicItem — DECLARES_PROPERTY → items.vehicle_items.BasicItem.itemTypeName (Runtime property descriptor)
- items.vehicle_items.BasicItem — DECLARES_PROPERTY → items.vehicle_items.BasicItem.longDescriptionSpecial (Runtime property descriptor)
- items.vehicle_items.BasicItem — DECLARES_PROPERTY → items.vehicle_items.BasicItem.shortDescriptionSpecial (Runtime property descriptor)
- items.vehicle_items.BasicItem — DECLARES_PROPERTY → items.vehicle_items.BasicItem.shortUserString (Runtime property descriptor)
- items.vehicle_items.BasicItem — DECLARES_PROPERTY → items.vehicle_items.BasicItem.userString (Runtime property descriptor)
- items.vehicle_items.BasicItem — INHERITS → items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.vehicle_items.CHASSIS_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicle_items.Chassis — DECLARES_METHOD → items.vehicle_items.Chassis.copy (Runtime class dictionary)
- items.vehicle_items.Chassis — DECLARES_PROPERTY → items.vehicle_items.Chassis.chassisType (Runtime property descriptor)
- items.vehicle_items.Chassis — DECLARES_PROPERTY → items.vehicle_items.Chassis.isTrackWithinTrack (Runtime property descriptor)
- items.vehicle_items.Chassis — DECLARES_PROPERTY → items.vehicle_items.Chassis.totalBBox (Runtime property descriptor)
- items.vehicle_items.Chassis — INHERITS → items.vehicle_items.InstallableItem (Runtime class __bases__)
- items.vehicle_items.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.vehicle_items.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.vehicle_items.Engine — DECLARES_METHOD → items.vehicle_items.Engine.copy (Runtime class dictionary)
- items.vehicle_items.Engine — INHERITS → items.vehicle_items.InstallableItem (Runtime class __bases__)
- items.vehicle_items.FuelTank — INHERITS → items.vehicle_items.InstallableItem (Runtime class __bases__)
- items.vehicle_items.Gun — DECLARES_METHOD → items.vehicle_items.Gun.copy (Runtime class dictionary)
- items.vehicle_items.Gun — DECLARES_PROPERTY → items.vehicle_items.Gun.hasClip (Runtime property descriptor)
- items.vehicle_items.Gun — DECLARES_PROPERTY → items.vehicle_items.Gun.multiGun (Runtime property descriptor)
- items.vehicle_items.Gun — DECLARES_PROPERTY → items.vehicle_items.Gun.prefabBased (Runtime property descriptor)
- items.vehicle_items.Gun — INHERITS → items.vehicle_items.InstallableItem (Runtime class __bases__)
- items.vehicle_items.Hull — DECLARES_METHOD → items.vehicle_items.Hull.copy (Runtime class dictionary)
- items.vehicle_items.Hull — DECLARES_PROPERTY → items.vehicle_items.Hull.hitTester (Runtime property descriptor)
- items.vehicle_items.Hull — INHERITS → items.basic_item.BasicItem (Runtime class __bases__)
- items.vehicle_items.InstallableItem — DECLARES_METHOD → items.vehicle_items.InstallableItem.copy (Runtime class dictionary)
- items.vehicle_items.InstallableItem — DECLARES_PROPERTY → items.vehicle_items.InstallableItem.chanceToHit (Runtime property descriptor)
- items.vehicle_items.InstallableItem — DECLARES_PROPERTY → items.vehicle_items.InstallableItem.healthBurnPerSec (Runtime property descriptor)
- items.vehicle_items.InstallableItem — DECLARES_PROPERTY → items.vehicle_items.InstallableItem.healthRegenPerSec (Runtime property descriptor)
- items.vehicle_items.InstallableItem — DECLARES_PROPERTY → items.vehicle_items.InstallableItem.hitTester (Runtime property descriptor)
- items.vehicle_items.InstallableItem — DECLARES_PROPERTY → items.vehicle_items.InstallableItem.hysteresisHealth (Runtime property descriptor)
- items.vehicle_items.InstallableItem — DECLARES_PROPERTY → items.vehicle_items.InstallableItem.maxHealth (Runtime property descriptor)
- items.vehicle_items.InstallableItem — DECLARES_PROPERTY → items.vehicle_items.InstallableItem.maxRegenHealth (Runtime property descriptor)
- items.vehicle_items.InstallableItem — DECLARES_PROPERTY → items.vehicle_items.InstallableItem.maxRepairCost (Runtime property descriptor)
- items.vehicle_items.InstallableItem — DECLARES_PROPERTY → items.vehicle_items.InstallableItem.repairCost (Runtime property descriptor)
- items.vehicle_items.InstallableItem — DECLARES_PROPERTY → items.vehicle_items.InstallableItem.repairSpeedLimiter (Runtime property descriptor)
- items.vehicle_items.InstallableItem — DECLARES_PROPERTY → items.vehicle_items.InstallableItem.repairTime (Runtime property descriptor)
- items.vehicle_items.InstallableItem — INHERITS → items.vehicle_items.VehicleItem (Runtime class __bases__)
- items.vehicle_items.List — INHERITS → __builtin__.list (Runtime class __bases__)
- items.vehicle_items.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- items.vehicle_items.Radio — DECLARES_METHOD → items.vehicle_items.Radio.copy (Runtime class dictionary)
- items.vehicle_items.Radio — INHERITS → items.vehicle_items.InstallableItem (Runtime class __bases__)
- items.vehicle_items.RandomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicle_items.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicle_items.SHELL_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicle_items.Sequence — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- items.vehicle_items.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- items.vehicle_items.Sequence — INHERITS → typing.Container (Runtime class __bases__)
- items.vehicle_items.Sequence — INHERITS → typing.Iterable (Runtime class __bases__)
- items.vehicle_items.Shell — DECLARES_METHOD → items.vehicle_items.Shell.checkMechanics (Runtime class dictionary)
- items.vehicle_items.Shell — DECLARES_METHOD → items.vehicle_items.Shell.checkType (Runtime class dictionary)
- items.vehicle_items.Shell — DECLARES_PROPERTY → items.vehicle_items.Shell.hasStun (Runtime property descriptor)
- items.vehicle_items.Shell — DECLARES_PROPERTY → items.vehicle_items.Shell.isArmorPercingType (Runtime property descriptor)
- items.vehicle_items.Shell — DECLARES_PROPERTY → items.vehicle_items.Shell.isForceFinite (Runtime property descriptor)
- items.vehicle_items.Shell — DECLARES_PROPERTY → items.vehicle_items.Shell.isInfinite (Runtime property descriptor)
- items.vehicle_items.Shell — DECLARES_PROPERTY → items.vehicle_items.Shell.isModernHE (Runtime property descriptor)
- items.vehicle_items.Shell — DECLARES_PROPERTY → items.vehicle_items.Shell.isPiercingDistanceDependent (Runtime property descriptor)
- items.vehicle_items.Shell — DECLARES_PROPERTY → items.vehicle_items.Shell.kind (Runtime property descriptor)
- items.vehicle_items.Shell — DECLARES_PROPERTY → items.vehicle_items.Shell.kindIdx (Runtime property descriptor)
- items.vehicle_items.Shell — DECLARES_PROPERTY → items.vehicle_items.Shell.prereqEffectIndexes (Runtime property descriptor)
- items.vehicle_items.Shell — INHERITS → items.basic_item.BasicItem (Runtime class __bases__)
- items.vehicle_items.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.vehicle_items.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.vehicle_items.Turret — DECLARES_METHOD → items.vehicle_items.Turret.copy (Runtime class dictionary)
- items.vehicle_items.Turret — DECLARES_PROPERTY → items.vehicle_items.Turret.isGunCarriage (Runtime property descriptor)
- items.vehicle_items.Turret — INHERITS → items.vehicle_items.InstallableItem (Runtime class __bases__)
- items.vehicle_items.Type — INHERITS → typing.Generic (Runtime class __bases__)
- items.vehicle_items.VEHICLE_ITEM_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicle_items.VehicleItem — DECLARES_METHOD → items.vehicle_items.VehicleItem.copy (Runtime class dictionary)
- items.vehicle_items.VehicleItem — INHERITS → items.basic_item.BasicItem (Runtime class __bases__)
- items.vehicle_items._ShallowCopyWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicle_items — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- items.vehicle_items — IMPORTS → Math (Runtime module namespace reference)
- items.vehicle_items — IMPORTS → functools (Runtime module namespace reference)
- items.vehicle_items — IMPORTS → items.components.chassis_components (Runtime module namespace reference)
- items.vehicle_items — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.vehicle_items — IMPORTS → items.components.gun_components (Runtime module namespace reference)
- items.vehicle_items — IMPORTS → items.components.shared_components (Runtime module namespace reference)
- items.vehicle_items — IMPORTS → items.components.shell_components (Runtime module namespace reference)
- items.vehicle_items — IMPORTS → items.components.sound_components (Runtime module namespace reference)
- items.vehicle_items — IMPORTS → nations (Runtime module namespace reference)
- items.vehicle_items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:42Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 88 relationships.
