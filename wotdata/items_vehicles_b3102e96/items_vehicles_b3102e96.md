# items.vehicles runtime API

- Module: items.vehicles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:45Z
- Symbols: 792
- Resources: 0

## Runtime symbols

### items.vehicles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 458, 
  "attribute_names": [
    "ACTION_LABEL_TO_TYPE", 
    "AIRSTRIKE_DATA", 
    "ALLOWED_CURRENCIES_FOR_BUY_MODIFICATION_STEP", 
    "ALLOWED_CURRENCIES_FOR_CUSTOM_ROLE_SLOT_CHANGE", 
    "ALLOWED_CURRENCIES_FOR_TREE_STEP", 
    "ARTILLERY_DATA", 
    "Any", 
    "ApplyArea", 
    "BattleModifiers", 
    "BattleParams", 
    "BigWorld", 
    "BoundingBoxManager", 
    "BurnoutAnimationConfig", 
    "CAMOUFLAGE_KINDS", 
    "CAMOUFLAGE_KIND_INDICES", 
    "CUSTOM_ROLE_SLOT_CHANGE_PRICE", 
    "Cache", 
    "CamouflageTilingType", 
    "CamouflageTilingTypeNameToType", 
    "CollectorVehicleConsts", 
    "CompositeVehicleDescriptor", 
    "CustomEffect", 
    "CustomEffectsDescriptor", 
    "DAMAGE_STICKERS_DATA", 
    "DEVICE_TANKMAN_NAMES_TO_VEHICLE_EXTRA_NAMES", 
    "DYNAMIC_ATTR_PREFIX", 
    "DamageAbsorptionLabelToType", 
    "DefaultDict", 
    "Dict", 
    "EFFECT_MATERIALS", 
    "EQUIPMENT_TYPES_ORDER", 
    "ERROR_MSG", 
    "EXTENDED_VEHICLE_TYPE_ID_FLAG", 
    "EffectsList", 
    "EmblemSlot", 
    "EnhancementItem", 
    "ExhaustEffectDescriptor", 
    "FORCE_FINITE_SHELL_TAG", 
    "FrozenSet", 
    "Generator", 
    "GunInstallationSlot", 
    "HighExplosiveImpact", 
    "HighExplosiveImpactParams", 
    "HitTesterManager", 
    "IDS_BY_NAMES", 
    "IGR_TYPE", 
    "INFINITE_SHELL_TAG", 
    "IS_BASEAPP", 
    "IS_BOT", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_COMMON_ENV", 
    "IS_PROCESS_REPLAY", 
    "IS_RENTALS_ENABLED", 
    "IS_UE_EDITOR", 
    "IS_WEB", 
    "ITEM_DEFS_PATH", 
    "ITEM_TYPES", 
    "ItemsPrices", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "LevelsFactor", 
    "List", 
    "MAX_OPTIONAL_DEVICES_SLOTS", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "MODES_WITHOUT_CRYSTAL_EARNINGS", 
    "MODIFIER_FILTER_TYPE", 
    "ModifiersContext", 
    "ModuleKind", 
    "MultiGun", 
    "MultiGunInstance", 
    "NATIONAL_EMBLEMS", 
    "NUM_INSCRIPTION_COLORS", 
    "NUM_SHELLS_SLOTS", 
    "NoneVehicleSelector", 
    "Optional", 
    "POST_PROGRESSION_ALL_PRICES", 
    "POST_PROGRESSION_BUY_MODIFICATIONS_PRICES", 
    "POST_PROGRESSION_UNLOCK_MODIFICATIONS_PRICES", 
    "PREMIUM_IGR_TAGS", 
    "PostProgressionCache", 
    "PrefabEffects", 
    "ProjectionDecalMatchingTags", 
    "ROLE_LABEL_TO_TYPE", 
    "ROLE_LEVELS", 
    "ROLE_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "RandomizationType", 
    "ReflectionMetaclass", 
    "ReloadEffect", 
    "ResMgr", 
    "SHELL_MECHANICS_TYPE", 
    "SHELL_TYPES", 
    "STATIC_ATTR_PREFIX", 
    "SelectorDescFactory", 
    "Set", 
    "ShootImpulseApplicationPoint", 
    "SoftException", 
    "SupplySlotsStorage", 
    "SupplySlotsStorageCache", 
    "TYPE_CHECKING", 
    "TrackBreakMode", 
    "Tuple", 
    "Union", 
    "VEHICLE_CLASSES", 
    "VEHICLE_CLASS_TAGS", 
    "VEHICLE_DEVICE_INDICES", 
    "VEHICLE_DEVICE_TYPE_NAMES", 
    "VEHICLE_HEALTH_DECIMALS", 
    "VEHICLE_ITEM_TYPES", 
    "VEHICLE_LEVELS_EARN_CRYSTAL", 
    "VEHICLE_MISC_ATTRIBUTE_FACTOR_INDICES", 
    "VEHICLE_MISC_ATTRIBUTE_FACTOR_NAMES", 
    "VEHICLE_MODE", 
    "VEHICLE_MODE_FILE_SUFFIX", 
    "VEHICLE_PHYSICS_TYPE", 
    "VEHICLE_SECRET_TAG", 
    "VEHICLE_SIEGE_STATE", 
    "VEHICLE_TANKMAN_TYPE_NAMES", 
    "VEH_SKILL_TREE_ID_OFFSET", 
    "Vector2", 
    "Vector3", 
    "VehicleComponents", 
    "VehicleDescr", 
    "VehicleDescrType", 
    "VehicleDescriptor", 
    "VehicleList", 
    "VehiclePartName", 
    "VehicleSelector", 
    "VehicleType", 
    "VehicleValue", 
    "Vehicular", 
    "WGPickleSerializer", 
    "WHEEL_SIZE_COEF", 
    "_CHASSIS", 
    "_CUSTOMIZATION_EPOCH", 
    "_CUSTOMIZATION_XML_PATH", 
    "_CacheSerializer", 
    "_DEFAULT_HEALTH_BURN_PER_SEC_LOSS_FRACTION", 
    "_DEFAULT_VEHICLE_ATTRIBUTE_FACTORS", 
    "_EMPTY_CAMOUFLAGE", 
    "_EMPTY_CAMOUFLAGES", 
    "_EMPTY_EMBLEM", 
    "_EMPTY_EMBLEMS", 
    "_EMPTY_INSCRIPTION", 
    "_EMPTY_INSCRIPTIONS", 
    "_ENGINE", 
    "_EQUIPMENT", 
    "_FUEL_TANK", 
    "_GUN", 
    "_ITEM_STATUS", 
    "_OPTIONALDEVICE", 
    "_PREFAB_EFFECTS_XML_PATH", 
    "_RADIO", 
    "_RANGE_4", 
    "_SHELL", 
    "_TANKMAN", 
    "_TURRET", 
    "_VEHICLE", 
    "_VEHICLE_TYPE_XML_PATH", 
    "_auxSerializingData", 
    "_collectComponents", 
    "_collectReqItemsRecursively", 
    "_combineVehicleCompactDescr", 
    "_copyPriceForItem", 
    "_createCache", 
    "_createCacheClient", 
    "_damagedStateGroupEffectKindNames", 
    "_deduceNamesFromTankXmlPath", 
    "_defaultLocalReader", 
    "_descrByID", 
    "_extractNeededPrereqs", 
    "_findDescrByID", 
    "_g_boolMatInfoParams", 
    "_g_prices", 
    "_getAmmoForGun", 
    "_i", 
    "_itemGetters", 
    "_itemTypeNameMap", 
    "_joinCustomizationParams", 
    "_makeExtraNames", 
    "_name", 
    "_packIDAndDuration", 
    "_parseFloatArrList", 
    "_parseFloatList", 
    "_parseSectionList", 
    "_provideMultipleExtras", 
    "_readAODecals", 
    "_readAndRegisterDamageStickerTextureParams", 
    "_readArmor", 
    "_readArtefacts", 
    "_readAutoShootGun", 
    "_readAxleRiseParams", 
    "_readBrokenTrackLosses", 
    "_readBrokenWheelLosses", 
    "_readBurnout", 
    "_readCamouflage", 
    "_readCamouflageTilingSettings", 
    "_readCamouflageTilingType", 
    "_readCamouflageTilings", 
    "_readChassis", 
    "_readChassisEffectGroups", 
    "_readChassisLocals", 
    "_readClientAdjustmentFactors", 
    "_readClientAdjustmentSection", 
    "_readColor", 
    "_readColors", 
    "_readCommonConfig", 
    "_readComponents", 
    "_readCrew", 
    "_readCustomEffectGroups", 
    "_readCustomizableAreas", 
    "_readCustomization", 
    "_readDamageByStaticsChances", 
    "_readDamageStickers", 
    "_readDeviceTypes", 
    "_readDrivenJoints", 
    "_readEffectGroups", 
    "_readEngine", 
    "_readEngineLocal", 
    "_readExtraLocals", 
    "_readExtrasProtection", 
    "_readFakeGearBox", 
    "_readFakeTurretIndices", 
    "_readFuelTank", 
    "_readGun", 
    "_readGunBurst", 
    "_readGunClip", 
    "_readGunClipAutoreload", 
    "_readGunControllableReload", 
    "_readGunDualAccuracyParams", 
    "_readGunDualGunParams", 
    "_readGunLocals", 
    "_readGunPitchConstraints", 
    "_readGunPitchLimits", 
    "_readGunPitchLimitsSiege", 
    "_readGunShotDispersionFactors", 
    "_readGunTwinGunParams", 
    "_readHitTester", 
    "_readHull", 
    "_readHullAimingParams", 
    "_readHullVariants", 
    "_readIGRType", 
    "_readImpactParams", 
    "_readImpactParamsLocal", 
    "_readInstallableComponents", 
    "_readItemMechanicsParams", 
    "_readLevel", 
    "_readMaterials", 
    "_readMechanicSubtypes", 
    "_readMultiGun", 
    "_readMultiGunState", 
    "_readMuzzleBrake", 
    "_readNationVehiclesByNames", 
    "_readNations", 
    "_readOptDevsOverrides", 
    "_readPlayerEmblems", 
    "_readPlayerInscriptions", 
    "_readPostProgressionPricesOverrides", 
    "_readPrefabEffect", 
    "_readPriceForItem", 
    "_readPriceForOperation", 
    "_readPriceForProgressionLvl", 
    "_readPrimaryArmor", 
    "_readPrimaryArmorKinds", 
    "_readRadio", 
    "_readRecoilEffectGroups", 
    "_readReloadEffectGroups", 
    "_readRepaintParams", 
    "_readRocketAccelerationParams", 
    "_readSecondaryGunID", 
    "_readShell", 
    "_readShellLocal", 
    "_readShells", 
    "_readShootImpulses", 
    "_readShot", 
    "_readShotEffectGroups", 
    "_readShotEffects", 
    "_readShotLocal", 
    "_readSiegeModeParams", 
    "_readSteeringAngles", 
    "_readTags", 
    "_readTrackBreakMode", 
    "_readTrackPairs", 
    "_readTurret", 
    "_readTurretDetachmentEffects", 
    "_readTurretLocals", 
    "_readUnlocks", 
    "_readVehicleEffects", 
    "_readVehicleMechanics", 
    "_readVehicleRoles", 
    "_readXPhysics", 
    "_readXPhysicsClient", 
    "_readXPhysicsEditor", 
    "_readXPhysicsMode", 
    "_selectCrewExtras", 
    "_shellKinds", 
    "_splitVehicleCompactDescr"
  ]
}

### items.vehicles.AIRSTRIKE_DATA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles.ARTILLERY_DATA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles.ApplyArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ApplyArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "appliedTo", 
      "appliedRange"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "65535"
    ], 
    "filename": "scripts/common/items/components/c11n_constants.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

### items.vehicles.BattleModifiers._BattleModifiers__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "31"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aspect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "domain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descr", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "31"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BattleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 110, 
  "attribute_names": [
    "AIMING_TIME", 
    "ALL", 
    "AMMO_BAY_HEALTH", 
    "ARMOR_DAMAGE_FIRST", 
    "ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_FIRST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_CONE_ANGLE", 
    "ARMOR_SPALLS_DAMAGE_ABSORPTION", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_FIRST", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_LAST", 
    "ARMOR_SPALLS_IMPACT_RADIUS", 
    "AUTORELOAD_TIME", 
    "AUTO_SHOOT_DISPERSION_PER_SHOT", 
    "AUTO_SHOOT_MAX_SHOT_DISPERSION_FACTOR", 
    "BATTLE_LENGTH", 
    "BK_MAX_SPEED", 
    "BONUS_CAPS_OVERRIDES", 
    "BURST_INTERVAL", 
    "CALIBER_TO_EXPLOSION_RADIUS", 
    "CHANGE_SHELL_TYPE", 
    "CHASSIS_DECALS", 
    "CHASSIS_HEALTH", 
    "CLIP_INTERVAL", 
    "CRYSTAL_REWARDS", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_RANDOMIZATION", 
    "DAMAGE_RANDOMIZATION_TYPE", 
    "DESTRUCTION_EFFECT", 
    "DEVICE_DAMAGE_FIRST", 
    "DEVICE_DAMAGE_LAST", 
    "DIRT_RELEASE_RATE", 
    "DISP_FACTOR_AFTER_SHOT", 
    "DISP_FACTOR_CHASSIS_MOVEMENT", 
    "DISP_FACTOR_CHASSIS_ROTATION", 
    "DISP_FACTOR_TURRET_ROTATION", 
    "DISP_FACTOR_WHILE_GUN_DAMAGED", 
    "DIVING_DESTRUCTION_DELAY", 
    "DYNAMIC", 
    "ENGINE_FIRE_FACTOR", 
    "ENGINE_HEALTH", 
    "ENGINE_POWER", 
    "ENGINE_SOUNDS", 
    "ENV_CHASSIS_DAMAGE", 
    "ENV_HULL_DAMAGE", 
    "ENV_MODULE_DAMAGE_CHANCE", 
    "ENV_TANKMAN_DAMAGE_CHANCE", 
    "EQUIPMENT_COOLDOWN", 
    "EXHAUST_EFFECTS", 
    "FAKE_MODIFIER", 
    "FORCED_RELOAD_TIME", 
    "FUEL_TANK_HEALTH", 
    "FULL_DESTRUCTION_EFFECT", 
    "FWD_FRICTION", 
    "FW_MAX_SPEED", 
    "GOLD_RESERVE_GAINS", 
    "GRAVITY_FACTOR", 
    "GUN_EFFECTS", 
    "GUN_HEALTH", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "GUN_ROTATION_SPEED", 
    "INVISIBILITY_FACTOR_AT_SHOT", 
    "INVISIBILITY_ON_MOVE", 
    "INVISIBILITY_ON_STILL", 
    "MAX_DIRT", 
    "MODE_CREDITS_FACTOR", 
    "NORMALIZATION_ANGLE", 
    "PIERCING_POWER_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_LAST", 
    "PIERCING_POWER_RANDOMIZATION", 
    "PIERCING_POWER_RANDOMIZATION_TYPE", 
    "POSTMORTEM_OVERRIDES", 
    "RADIO_DISTANCE", 
    "RELOAD_TIME", 
    "REPAIR_SPEED", 
    "RICOCHET_ANGLE", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "ROTATION_SPEED_ON_MOVE", 
    "ROTATION_SPEED_ON_STILL", 
    "SHELL_GRAVITY", 
    "SHELL_SPEED", 
    "SHELL_STUN", 
    "SHOT_DISPERSION_RADIUS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SIDE_FRICTION", 
    "SOUND_NOTIFICATIONS", 
    "STUN_FACTOR_ENGINE_POWER", 
    "STUN_FACTOR_MAX_SPEED", 
    "STUN_FACTOR_TURRET_TRAVERSE", 
    "STUN_FACTOR_VEHICLE_ROTATION_SPEED", 
    "SURVEYING_DEVICE_HEALTH", 
    "TURRET_PRESSURE_DAMAGE", 
    "TURRET_RAMMING_DAMAGE", 
    "TURRET_ROTATION_SPEED", 
    "TURRET_ROTATOR_HEALTH", 
    "TWIN_GUN_RELOAD_TIME", 
    "VEHICLE_AOI_RADIUS", 
    "VEHICLE_HEALTH", 
    "VEHICLE_PRESSURE_DAMAGE", 
    "VEHICLE_RAMMING_DAMAGE", 
    "VISION_MAX_RADIUS", 
    "VISION_MIN_RADIUS", 
    "VISION_RADIUS", 
    "VISION_TIME", 
    "VSE_MODIFIER"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### items.vehicles.BoundingBoxManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "activeBBox", 
    "crashedBBox", 
    "normalBBox", 
    "setStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.BoundingBoxManager.activeBBox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.BoundingBoxManager"
}

### items.vehicles.BoundingBoxManager.crashedBBox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.BoundingBoxManager"
}

### items.vehicles.BoundingBoxManager.normalBBox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.BoundingBoxManager"
}

### items.vehicles.BoundingBoxManager.setStatus

- Kind: method
- Signature: (self, modelStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BoundingBoxManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelStatus"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.BurnoutAnimationConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BurnoutAnimationConfig(accumImpulseMag, dischargeImpulseMag, timeToAccumImpulse)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accumImpulseMag", 
    "dischargeImpulseMag", 
    "timeToAccumImpulse"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.vehicles.BurnoutAnimationConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.BurnoutAnimationConfig", 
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

### items.vehicles.BurnoutAnimationConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BurnoutAnimationConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.vehicles.BurnoutAnimationConfig", 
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

### items.vehicles.BurnoutAnimationConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BurnoutAnimationConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.vehicles.BurnoutAnimationConfig", 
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

### items.vehicles.BurnoutAnimationConfig.accumImpulseMag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.BurnoutAnimationConfig"
}

### items.vehicles.BurnoutAnimationConfig.dischargeImpulseMag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.BurnoutAnimationConfig"
}

### items.vehicles.BurnoutAnimationConfig.timeToAccumImpulse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.BurnoutAnimationConfig"
}

### items.vehicles.CUSTOM_ROLE_SLOT_CHANGE_PRICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles.Cache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 100, 
  "attribute_names": [
    "NATION_COMPONENTS_SECTION", 
    "NATION_ITEM_SOURCE", 
    "_Cache__camouflageBonusDelta", 
    "_Cache__chassis", 
    "_Cache__chassisIDs", 
    "_Cache__commonConfig", 
    "_Cache__customEffects", 
    "_Cache__customization", 
    "_Cache__customization20", 
    "_Cache__damageStickers", 
    "_Cache__engineIDs", 
    "_Cache__engines", 
    "_Cache__equipmentIDs", 
    "_Cache__equipments", 
    "_Cache__fuelTankIDs", 
    "_Cache__fuelTanks", 
    "_Cache__getList", 
    "_Cache__gunEffects", 
    "_Cache__gunIDs", 
    "_Cache__gunRecoilEffects", 
    "_Cache__gunReloadEffects", 
    "_Cache__guns", 
    "_Cache__loadOptionalDevices", 
    "_Cache__moduleKind", 
    "_Cache__optionalDeviceIDs", 
    "_Cache__optionalDevices", 
    "_Cache__playerEmblems", 
    "_Cache__postProgression", 
    "_Cache__prefabEffects", 
    "_Cache__radioIDs", 
    "_Cache__radios", 
    "_Cache__readNation", 
    "_Cache__requestOncePrereqs", 
    "_Cache__roles", 
    "_Cache__shellIDs", 
    "_Cache__shells", 
    "_Cache__shotEffects", 
    "_Cache__shotEffectsIndexes", 
    "_Cache__shotEffectsNames", 
    "_Cache__supplySlots", 
    "_Cache__supplySlotsStorages", 
    "_Cache__turretDetachmentEffects", 
    "_Cache__turretIDs", 
    "_Cache__turrets", 
    "_Cache__vehicleEffects", 
    "_Cache__vehicleMechanics", 
    "_Cache__vehicles", 
    "_customEffects", 
    "_gunRecoilEffects", 
    "_gunReloadEffects", 
    "_readModulesLists", 
    "_turretDetachmentEffects", 
    "_vehicleEffects", 
    "chassis", 
    "chassisIDs", 
    "clearPrereqs", 
    "commonConfig", 
    "customization", 
    "customization20", 
    "damageStickers", 
    "defaultPrefabEffects", 
    "engineIDs", 
    "engines", 
    "equipmentCDsByTags", 
    "equipmentIDs", 
    "equipments", 
    "exhaustEffect", 
    "exhaustEffects", 
    "fuelTankIDs", 
    "fuelTanks", 
    "getCamouflageBonusDelta", 
    "getEquipmentByName", 
    "getGunRecoilEffects", 
    "getOptionalDeviceByName", 
    "getVehicleEffect", 
    "getVehicles", 
    "gunEffects", 
    "gunIDs", 
    "guns", 
    "moduleKind", 
    "optionalDeviceIDs", 
    "optionalDevices", 
    "playerEmblems", 
    "postProgression", 
    "prefabEffects", 
    "radioIDs", 
    "radios", 
    "requestOncePrereqs", 
    "roles", 
    "shellIDs", 
    "shells", 
    "shotEffects", 
    "shotEffectsIndexes", 
    "shotEffectsNames", 
    "supplySlots", 
    "supplySlotsStorage", 
    "turretIDs", 
    "turrets", 
    "vehicle", 
    "vehicleMechanics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.Cache._Cache__getList

- Kind: method
- Signature: (self, nationID, listName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nationID", 
      "listName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache._Cache__loadOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache._Cache__readNation

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache._customEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache._gunRecoilEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache._gunReloadEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache._readModulesLists

- Kind: method
- Signature: (self, xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache._turretDetachmentEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache._vehicleEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache.chassis

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.chassisIDs

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.clearPrereqs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.commonConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache.customization

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.customization20

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "createNew"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.damageStickers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache.defaultPrefabEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache.engineIDs

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.engines

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.equipmentCDsByTags

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicles.Cache.equipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.equipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.exhaustEffect

- Kind: method
- Signature: (self, effectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.exhaustEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache.fuelTankIDs

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.fuelTanks

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.getCamouflageBonusDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.getEquipmentByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.getGunRecoilEffects

- Kind: method
- Signature: (self, effectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.getOptionalDeviceByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.getVehicleEffect

- Kind: method
- Signature: (self, effectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.gunEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache.gunIDs

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.guns

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.moduleKind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache.optionalDeviceIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.optionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.playerEmblems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.postProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.prefabEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache.radioIDs

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.radios

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.requestOncePrereqs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.shellIDs

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.shells

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.shotEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache.shotEffectsIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache.shotEffectsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.Cache.supplySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.supplySlotsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.turretIDs

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.turrets

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.vehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.Cache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "nationID", 
      "vehicleTypeID", 
      "vehMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Cache.vehicleMechanics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Cache"
}

### items.vehicles.CamouflageTilingType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ABSOLUTE", 
    "LEGACY", 
    "NONE", 
    "RANGE", 
    "RELATIVE", 
    "RELATIVEWITHFACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.CollectorVehicleConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COLLECTOR_MEDAL_PREFIX", 
    "COLLECTOR_VEHICLES_TAG", 
    "CONFIG_NAME", 
    "IS_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.CompositeVehicleDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_CompositeVehicleDescriptor__installGun", 
    "currentDescr", 
    "defaultVehicleDescr", 
    "installComponent", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "onSiegeStateChanged", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "siegeVehicleDescr", 
    "vehicleMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.CompositeVehicleDescriptor._CompositeVehicleDescriptor__installGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunID", 
      "turretPositionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CompositeVehicleDescriptor.currentDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

### items.vehicles.CompositeVehicleDescriptor.defaultVehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

### items.vehicles.CompositeVehicleDescriptor.installComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CompositeVehicleDescriptor.installEnhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enhancements", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CompositeVehicleDescriptor.installModifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modificationIDs", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CompositeVehicleDescriptor.installOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevSequence"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CompositeVehicleDescriptor.installOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "slotIdx", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CompositeVehicleDescriptor.installTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "turretCompactDescr", 
      "gunCompactDescr", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CompositeVehicleDescriptor.onSiegeStateChanged

- Kind: method
- Signature: (self, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CompositeVehicleDescriptor.rebuildAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CompositeVehicleDescriptor.removeOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CompositeVehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CompositeVehicleDescriptor.siegeVehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

### items.vehicles.CompositeVehicleDescriptor.vehicleMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.CompositeVehicleDescriptor"
}

### items.vehicles.CustomEffectsDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CustomEffectsDescriptor__effects", 
    "create", 
    "destroy", 
    "effects", 
    "getActiveEffects", 
    "getDescriptor"
  ], 
  "bases": [
    "CustomEffect.EffectDescriptorBase"
  ]
}

### items.vehicles.CustomEffectsDescriptor.create

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CustomEffectsDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CustomEffectsDescriptor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CustomEffectsDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CustomEffectsDescriptor.effects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.CustomEffectsDescriptor"
}

### items.vehicles.CustomEffectsDescriptor.getActiveEffects

- Kind: method
- Signature: (self, effects, args, resetEffectArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CustomEffectsDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effects", 
      "args", 
      "resetEffectArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.CustomEffectsDescriptor.getDescriptor

- Kind: method
- Signature: (dataSection, customDescriptors, xmlCtx, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.CustomEffectsDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "dataSection", 
      "customDescriptors", 
      "xmlCtx", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.DAMAGE_STICKERS_DATA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles.DYNAMIC_ATTR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles.DefaultDict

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
    "collections.defaultdict", 
    "typing.MutableMapping"
  ]
}

### items.vehicles.Dict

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

### items.vehicles.ERROR_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/bwdebug.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.vehicles.EXTENDED_VEHICLE_TYPE_ID_FLAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles.EmblemSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EmblemSlot(rayStart, rayEnd, rayUp, size, hideIfDamaged, type, isMirrored, isUVProportional, emblemId)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "emblemId", 
    "hideIfDamaged", 
    "isMirrored", 
    "isUVProportional", 
    "rayEnd", 
    "rayStart", 
    "rayUp", 
    "size", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.vehicles.EmblemSlot._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.EmblemSlot", 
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

### items.vehicles.EmblemSlot._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EmblemSlot object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.vehicles.EmblemSlot", 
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

### items.vehicles.EmblemSlot._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EmblemSlot object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.vehicles.EmblemSlot", 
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

### items.vehicles.EmblemSlot.emblemId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.EmblemSlot"
}

### items.vehicles.EmblemSlot.hideIfDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.EmblemSlot"
}

### items.vehicles.EmblemSlot.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.EmblemSlot"
}

### items.vehicles.EmblemSlot.isUVProportional

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.EmblemSlot"
}

### items.vehicles.EmblemSlot.rayEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.EmblemSlot"
}

### items.vehicles.EmblemSlot.rayStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.EmblemSlot"
}

### items.vehicles.EmblemSlot.rayUp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.EmblemSlot"
}

### items.vehicles.EmblemSlot.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.EmblemSlot"
}

### items.vehicles.EmblemSlot.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.EmblemSlot"
}

### items.vehicles.EnhancementItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_OPERATION_IDS_TO_NAMES", 
    "_OPERATION_NAMES", 
    "_OPERATION_NAMES_TO_IDS", 
    "_operations", 
    "applyFactor", 
    "getOpIndex", 
    "getOpName", 
    "name", 
    "op", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.EnhancementItem.applyFactor

- Kind: method
- Signature: (self, factor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.EnhancementItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "factor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.EnhancementItem.getOpIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.EnhancementItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.EnhancementItem.getOpName

- Kind: method
- Signature: (cls, opIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.EnhancementItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "opIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ExhaustEffectDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ExhaustEffectDescriptor__descriptors", 
    "create", 
    "descriptors", 
    "getActiveEffects", 
    "nodes"
  ], 
  "bases": [
    "CustomEffect.EffectDescriptorBase"
  ]
}

### items.vehicles.ExhaustEffectDescriptor.create

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ExhaustEffectDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ExhaustEffectDescriptor.descriptors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.ExhaustEffectDescriptor"
}

### items.vehicles.ExhaustEffectDescriptor.getActiveEffects

- Kind: method
- Signature: (self, effects, args, resetEffectArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ExhaustEffectDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effects", 
      "args", 
      "resetEffectArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.FORCE_FINITE_SHELL_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles.FrozenSet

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
    "__builtin__.frozenset", 
    "typing.AbstractSet"
  ]
}

### items.vehicles.Generator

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
    "typing.Iterator"
  ]
}

### items.vehicles.GunInstallationSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_GunInstallationSlot__collectObjectSlots", 
    "_GunInstallationSlot__objectSlots", 
    "getPartSlotNameByIndex", 
    "getSlotPrefabs", 
    "gun", 
    "installationIndex", 
    "isMainInstallation", 
    "isMainInstallationIndex", 
    "objectSlots", 
    "partSlotName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.GunInstallationSlot._GunInstallationSlot__collectObjectSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.GunInstallationSlot.getPartSlotNameByIndex

- Kind: method
- Signature: (cls, installationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "installationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.GunInstallationSlot.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.GunInstallationSlot.isMainInstallation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.GunInstallationSlot.isMainInstallationIndex

- Kind: method
- Signature: (cls, installationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "installationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.GunInstallationSlot.objectSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.GunInstallationSlot"
}

### items.vehicles.GunInstallationSlot.partSlotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.GunInstallationSlot"
}

### items.vehicles.HighExplosiveImpact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "ARMOR_SPALLS", 
    "BLAST_WAVE", 
    "SHELL_FRAGMENTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.HighExplosiveImpactParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "armorDamage", 
    "coneAngleCos", 
    "damageAbsorptionType", 
    "deviceDamage", 
    "hasSplash", 
    "isActive", 
    "piercingSpalls", 
    "radius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.HitTesterManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CLIENT_CAPSULE_TAG", 
    "CLIENT_MODEL_TAG", 
    "CRASHED_MODEL_TAG", 
    "NORMAL_MODEL_TAG", 
    "SERVER_MODEL_TAG", 
    "_HitTesterManager__createHitTester", 
    "activeHitTester", 
    "crashedModelHitTester", 
    "initHitTesters", 
    "loadHitTesters", 
    "modelHitTester", 
    "save", 
    "setStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.HitTesterManager._HitTesterManager__createHitTester

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.HitTesterManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "modelTag"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.HitTesterManager.activeHitTester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.HitTesterManager"
}

### items.vehicles.HitTesterManager.crashedModelHitTester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.HitTesterManager"
}

### items.vehicles.HitTesterManager.initHitTesters

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.HitTesterManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.HitTesterManager.loadHitTesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.HitTesterManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.HitTesterManager.modelHitTester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.HitTesterManager"
}

### items.vehicles.HitTesterManager.save

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.HitTesterManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.HitTesterManager.setStatus

- Kind: method
- Signature: (self, modelStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.HitTesterManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelStatus"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.IGR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

### items.vehicles.INFINITE_SHELL_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.vehicles.IS_BOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.vehicles.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.vehicles.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.vehicles.IS_COMMON_ENV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.vehicles.IS_PROCESS_REPLAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.vehicles.IS_RENTALS_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.vehicles.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.vehicles.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.vehicles.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles.ITEM_TYPES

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

### items.vehicles.ItemsPrices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_tuplePrice", 
    "copy", 
    "get", 
    "getCrystalPrice", 
    "getPrice", 
    "getPrices", 
    "getSpecialItemPrices", 
    "hasPriceIn", 
    "intersect", 
    "items", 
    "override", 
    "tryGetPrice", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.ItemsPrices._tuplePrice

- Kind: method
- Signature: (priceInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "priceInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ItemsPrices.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ItemsPrices.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ItemsPrices.getCrystalPrice

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ItemsPrices.getPrice

- Kind: method
- Signature: (self, descriptor, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descriptor", 
      "currencyCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ItemsPrices.getPrices

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ItemsPrices.getSpecialItemPrices

- Kind: method
- Signature: (self, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencyCode"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ItemsPrices.hasPriceIn

- Kind: method
- Signature: (self, descriptor, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descriptor", 
      "currencyCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ItemsPrices.intersect

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ItemsPrices.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ItemsPrices.override

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "itemToPriceGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ItemsPrices.tryGetPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descriptor", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ItemsPrices.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicles.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicles.LevelsFactor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readFactorValues", 
    "applyLevelToAttrsDict", 
    "getActiveValue", 
    "opType", 
    "readLevelsFactor", 
    "readTypelessLevelsFactor", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.LevelsFactor._readFactorValues

- Kind: method
- Signature: (xmlCtx, section, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.LevelsFactor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.LevelsFactor.applyLevelToAttrsDict

- Kind: method
- Signature: (self, level, attrsDict, attrName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.LevelsFactor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "attrsDict", 
      "attrName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.LevelsFactor.getActiveValue

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.LevelsFactor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.LevelsFactor.readLevelsFactor

- Kind: method
- Signature: (xmlCtx, factorSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.LevelsFactor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "factorSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.LevelsFactor.readTypelessLevelsFactor

- Kind: method
- Signature: (xmlCtx, factorSection, factorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.LevelsFactor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "factorSection", 
      "factorName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.List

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

### items.vehicles.MAX_OPTIONAL_DEVICES_SLOTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles.MODIFIER_FILTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMMON", 
    "DEFAULT", 
    "SIEGE"
  ], 
  "bases": []
}

### items.vehicles.ModifiersContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ModifiersContext__modificationCtx", 
    "_ModifiersContext__modifiers", 
    "modificationCtx", 
    "modifiers"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### items.vehicles.ModifiersContext.modificationCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.ModifiersContext"
}

### items.vehicles.ModifiersContext.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.ModifiersContext"
}

### items.vehicles.ModuleKind

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "EXTERNAL", 
    "INTERNAL", 
    "TANKMEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.MultiGun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MultiGun(node, gunFire, position, shotOffset, shotPosition)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "gunFire", 
    "node", 
    "position", 
    "shotOffset", 
    "shotPosition"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.vehicles.MultiGun._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.MultiGun", 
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

### items.vehicles.MultiGun._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MultiGun object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.vehicles.MultiGun", 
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

### items.vehicles.MultiGun._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MultiGun object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.vehicles.MultiGun", 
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

### items.vehicles.MultiGun.gunFire

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGun"
}

### items.vehicles.MultiGun.node

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGun"
}

### items.vehicles.MultiGun.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGun"
}

### items.vehicles.MultiGun.shotOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGun"
}

### items.vehicles.MultiGun.shotPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGun"
}

### items.vehicles.MultiGunInstance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MultiGun(node, gunFire, position, shotOffset, shotPosition)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "gunFire", 
    "node", 
    "position", 
    "shotOffset", 
    "shotPosition"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.vehicles.MultiGunInstance._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.MultiGunInstance", 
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

### items.vehicles.MultiGunInstance._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MultiGun object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.vehicles.MultiGunInstance", 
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

### items.vehicles.MultiGunInstance._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MultiGun object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.vehicles.MultiGunInstance", 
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

### items.vehicles.MultiGunInstance.gunFire

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGunInstance"
}

### items.vehicles.MultiGunInstance.node

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGunInstance"
}

### items.vehicles.MultiGunInstance.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGunInstance"
}

### items.vehicles.MultiGunInstance.shotOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGunInstance"
}

### items.vehicles.MultiGunInstance.shotPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.MultiGunInstance"
}

### items.vehicles.NUM_INSCRIPTION_COLORS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles.NUM_SHELLS_SLOTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles.NoneVehicleSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "match", 
    "matches"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### items.vehicles.NoneVehicleSelector.match

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.NoneVehicleSelector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "excludedTags"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.NoneVehicleSelector.matches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.NoneVehicleSelector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeOrDescr", 
      "vehName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.PostProgressionCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_featureIDs", 
    "_features", 
    "_modificationIDs", 
    "_modifications", 
    "_pairIDs", 
    "_pairs", 
    "_prices", 
    "_readItems", 
    "_readPrices", 
    "_treeIDs", 
    "_trees", 
    "actionToStorage", 
    "featureIDs", 
    "features", 
    "getAction", 
    "getChildActions", 
    "getModificationByName", 
    "modificationIDs", 
    "modifications", 
    "pairIDs", 
    "pairs", 
    "prices", 
    "treeIDs", 
    "trees"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.PostProgressionCache._readItems

- Kind: method
- Signature: (self, xmlPath, classObj, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.PostProgressionCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlPath", 
      "classObj"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.vehicles.PostProgressionCache._readPrices

- Kind: method
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.PostProgressionCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.PostProgressionCache.featureIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

### items.vehicles.PostProgressionCache.features

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

### items.vehicles.PostProgressionCache.getAction

- Kind: method
- Signature: (self, actionType, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.PostProgressionCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.PostProgressionCache.getChildActions

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.PostProgressionCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.PostProgressionCache.getModificationByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.PostProgressionCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.PostProgressionCache.modificationIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

### items.vehicles.PostProgressionCache.modifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

### items.vehicles.PostProgressionCache.pairIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

### items.vehicles.PostProgressionCache.pairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

### items.vehicles.PostProgressionCache.prices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

### items.vehicles.PostProgressionCache.treeIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

### items.vehicles.PostProgressionCache.trees

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PostProgressionCache"
}

### items.vehicles.PrefabEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PrefabEffects(gun, shot, decals)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "decals", 
    "gun", 
    "shot"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.vehicles.PrefabEffects._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.PrefabEffects", 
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

### items.vehicles.PrefabEffects._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PrefabEffects object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.vehicles.PrefabEffects", 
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

### items.vehicles.PrefabEffects._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PrefabEffects object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.vehicles.PrefabEffects", 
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

### items.vehicles.PrefabEffects.decals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PrefabEffects"
}

### items.vehicles.PrefabEffects.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PrefabEffects"
}

### items.vehicles.PrefabEffects.shot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.PrefabEffects"
}

### items.vehicles.ProjectionDecalMatchingTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "COVER", 
    "MIMIC", 
    "SAFE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.ROLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

### items.vehicles.RandomizationType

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

### items.vehicles.ReflectionMetaclass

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

### items.vehicles.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ftPath", 
      "xml"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filePath", 
      "extensionsOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ResMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ResMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "filepath", 
      "createIfMissing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resourceID", 
      "recurse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.SHELL_MECHANICS_TYPE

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

### items.vehicles.SHELL_TYPES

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

### items.vehicles.STATIC_ATTR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles.SelectorDescFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "create", 
    "initFactory", 
    "readEffectLists", 
    "readNodes", 
    "releseFactory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.SelectorDescFactory.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.SelectorDescFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "selectorDesc", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.SelectorDescFactory.initFactory

- Kind: method
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.SelectorDescFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.SelectorDescFactory.readEffectLists

- Kind: method
- Signature: (dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.SelectorDescFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.SelectorDescFactory.readNodes

- Kind: method
- Signature: (dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.SelectorDescFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.SelectorDescFactory.releseFactory

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.SelectorDescFactory", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.Set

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
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### items.vehicles.ShootImpulseApplicationPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "SHOOT_POINT", 
    "VEHICLE_COM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.SoftException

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

### items.vehicles.SupplySlotsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL_IDS_KEY", 
    "_checkRestrictions", 
    "_slotIDs", 
    "_slotsByType", 
    "checkLayoutCompatibility", 
    "getAmountForType", 
    "getSlotByIdxInItemType", 
    "getSlotIDsByType", 
    "slotIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.SupplySlotsStorage._checkRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.SupplySlotsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.SupplySlotsStorage.checkLayoutCompatibility

- Kind: method
- Signature: (self, itemType, itemLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.SupplySlotsStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemLayout"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.SupplySlotsStorage.getAmountForType

- Kind: method
- Signature: (self, itemType, *subItemTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.SupplySlotsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemType"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3918, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.vehicles.SupplySlotsStorage.getSlotByIdxInItemType

- Kind: method
- Signature: (self, itemType, inItemTypeIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.SupplySlotsStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "inItemTypeIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.SupplySlotsStorage.getSlotIDsByType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.SupplySlotsStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "subItemType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.SupplySlotsStorage.slotIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.SupplySlotsStorage"
}

### items.vehicles.SupplySlotsStorageCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_SupplySlotsStorageCache__cache", 
    "getStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.SupplySlotsStorageCache.getStorage

- Kind: method
- Signature: (self, slotIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.SupplySlotsStorageCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIDs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.vehicles.TrackBreakMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "SLOW", 
    "STOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### items.vehicles.Tuple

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

### items.vehicles.VEHICLE_HEALTH_DECIMALS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles.VEHICLE_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DEFAULT", 
    "SIEGE"
  ], 
  "bases": []
}

### items.vehicles.VEHICLE_PHYSICS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "TANK", 
    "WHEELED_TECH"
  ], 
  "bases": []
}

### items.vehicles.VEHICLE_SECRET_TAG

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### items.vehicles.VEHICLE_SIEGE_STATE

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

### items.vehicles.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VEHICLE_SIEGE_STATE", 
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

### items.vehicles.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VEHICLE_SIEGE_STATE", 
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

### items.vehicles.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VEHICLE_SIEGE_STATE", 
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

### items.vehicles.VEH_SKILL_TREE_ID_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### items.vehicles.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Vector2"
}

### items.vehicles.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Vector2"
}

### items.vehicles.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Vector2"
}

### items.vehicles.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.Vector2"
}

### items.vehicles.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.Vector2"
}

### items.vehicles.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### items.vehicles.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Vector3"
}

### items.vehicles.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Vector3"
}

### items.vehicles.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Vector3"
}

### items.vehicles.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Vector3"
}

### items.vehicles.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "items.vehicles.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### items.vehicles.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.Vector3"
}

### items.vehicles.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.Vector3"
}

### items.vehicles.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.Vector3"
}

### items.vehicles.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.Vector3"
}

### items.vehicles.VehicleComponents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "chassis", 
    "engine", 
    "fuelTank", 
    "gun", 
    "hull", 
    "turret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.VehicleDescr

- Kind: function
- Signature: (compactDescr=, typeID=, typeName=, xmlPath=, extData=, forceUpdateAttrs=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "compactDescr", 
      "typeID", 
      "typeName", 
      "xmlPath", 
      "extData", 
      "forceUpdateAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 138, 
  "attribute_names": [
    "_VehicleDescriptor__activeGunShotIdx", 
    "_VehicleDescriptor__activeGunShotPosition", 
    "_VehicleDescriptor__activeTurretPos", 
    "_VehicleDescriptor__applyExternalData", 
    "_VehicleDescriptor__boundingRadius", 
    "_VehicleDescriptor__checkCompatibilityWithOptDevices", 
    "_VehicleDescriptor__computeWeight", 
    "_VehicleDescriptor__getChassisEffectNames", 
    "_VehicleDescriptor__getExtDataValue", 
    "_VehicleDescriptor__getIsHullAimingAvailable", 
    "_VehicleDescriptor__get_boundingRadius", 
    "_VehicleDescriptor__initFromCompactDescr", 
    "_VehicleDescriptor__installGun", 
    "_VehicleDescriptor__recoveryOriginalComponents", 
    "_VehicleDescriptor__selectBestHull", 
    "_VehicleDescriptor__selectTurretForGun", 
    "_VehicleDescriptor__setHullAndCall", 
    "_VehicleDescriptor__set_activeGunShotIndex", 
    "_VehicleDescriptor__set_activeGunShotPosition", 
    "_VehicleDescriptor__set_activeTurretPos", 
    "_VehicleDescriptor__updateAttributes", 
    "_customRoleSlotTypeId", 
    "_defaultMaxHealth", 
    "_maxHealth", 
    "_modifications", 
    "_optDevSlotsMap", 
    "_rebuildOptDevSlotsMap", 
    "_updateSupplySlots", 
    "activeGunShotIndex", 
    "activeGunShotPosition", 
    "activeTurretPosition", 
    "applyDescrModifyAttrs", 
    "applyModificationsAttrs", 
    "applyOptDevFactorsForAspect", 
    "applyOptionalDevicesMiscAttrs", 
    "battleModifiers", 
    "boundingRadius", 
    "camouflages", 
    "chassis", 
    "chassisCfg", 
    "clipReloadExtraName", 
    "computeBaseInvisibility", 
    "customRoleSlotTypeId", 
    "defaultMaxHealth", 
    "descrModifyAttrsApplied", 
    "engine", 
    "enhancements", 
    "extras", 
    "extrasDict", 
    "fuelTank", 
    "getComponentsByType", 
    "getCost", 
    "getDevices", 
    "getHitTesterManagers", 
    "getMaxRepairCost", 
    "getModificationsFilter", 
    "getOptDevSupplySlot", 
    "getPostProgressionDynAttrs", 
    "getPostProgressionModifications", 
    "getShot", 
    "getSlotPrefabs", 
    "gun", 
    "gunInstallations", 
    "gunReloadExtraName", 
    "hasAutoSiegeMode", 
    "hasBurnout", 
    "hasBurst", 
    "hasCharge", 
    "hasDualAccuracy", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTag", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "hull", 
    "installComponent", 
    "installCustomRoleSlot", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "isAutoShootGunVehicle", 
    "isDualgunVehicle", 
    "isHullAimingAvailable", 
    "isPitchHullAimingAvailable", 
    "isTrackWithinTrack", 
    "isTwinGunVehicle", 
    "isUnlimitedClipVehicle", 
    "isWheeledOnMoveRotation", 
    "isWheeledOnSpotRotation", 
    "isWheeledVehicle", 
    "isYawHullAimingAvailable", 
    "iterOptDevsWithSlots", 
    "keepPrereqs", 
    "level", 
    "makeCompactDescr", 
    "maxHealth", 
    "maxHullAimingPitch", 
    "mayInstallComponent", 
    "mayInstallOptDevsSequence", 
    "mayInstallOptionalDevice", 
    "mayInstallTurret", 
    "maySwapOptionalDevice", 
    "mechanicsParams", 
    "minHullAimingPitch", 
    "miscAttrs", 
    "modifications", 
    "name", 
    "objectSlots", 
    "observerPosOnChassis", 
    "observerPosOnTurret", 
    "onSiegeStateChanged", 
    "optionalDevices", 
    "physics", 
    "playerEmblems", 
    "playerInscriptions", 
    "prerequisites", 
    "radio", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "role", 
    "rollingFriction", 
    "setCamouflage", 
    "setPlayerEmblem", 
    "setPlayerInscription", 
    "shootExtraName", 
    "shot", 
    "supplySlots", 
    "swapOptionalDevice", 
    "turret", 
    "turrets", 
    "type", 
    "visibilityCheckPoints", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Kind: method
- Signature: (self, optDevicesLayouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__computeWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Kind: method
- Signature: (self, effectGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectGroup"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Kind: method
- Signature: (self, extData, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extData", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "vehMode", 
      "vehType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__installGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunID", 
      "turretPositionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Kind: method
- Signature: (self, turrets, chassis)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "turrets", 
      "chassis"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunID", 
      "turretPositionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Kind: method
- Signature: (self, hullDescr, callable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hullDescr", 
      "callable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Kind: method
- Signature: (self, shotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Kind: method
- Signature: (self, gunShotPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunShotPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Kind: method
- Signature: (self, turretPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "turretPosition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onAnyApp", 
      "updateDescrAttrs"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._rebuildOptDevSlotsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor._updateSupplySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.activeGunShotIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.activeGunShotPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.activeTurretPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.applyDescrModifyAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.applyModificationsAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.applyOptDevFactorsForAspect

- Kind: method
- Signature: (self, factors, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factors", 
      "aspect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.boundingRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.chassisCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.clipReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.computeBaseInvisibility

- Kind: method
- Signature: (self, crewFactor, camouflageId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "crewFactor", 
      "camouflageId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.customRoleSlotTypeId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.defaultMaxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.getComponentsByType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeName", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.getCost

- Kind: method
- Signature: (self, itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemPrices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.getDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.getHitTesterManagers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.getMaxRepairCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.getModificationsFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.getOptDevSupplySlot

- Kind: method
- Signature: (self, optDevCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.getPostProgressionDynAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.getPostProgressionModifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.getShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "styleName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.gunReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.hasAutoSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.hasBurnout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.hasBurst

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.hasCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.hasDualAccuracy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.hasHydraulicChassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.hasRocketAcceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.hasSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.hasStagedJetBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.hasTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.hasTurboshaftEngine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.hasWheeledDash

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.installComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.installCustomRoleSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "customRoleSlotTypeId", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.installEnhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enhancements", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.installModifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modificationIDs", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.installOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevSequence"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.installOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "slotIdx", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.installTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "turretCompactDescr", 
      "gunCompactDescr", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.isAutoShootGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.isDualgunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.isHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.isPitchHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.isTwinGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.isUnlimitedClipVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.isWheeledOnMoveRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.isWheeledOnSpotRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.isWheeledVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.isYawHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.iterOptDevsWithSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.keepPrereqs

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.maxHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.mayInstallComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "positionIndex", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.mayInstallOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevSequence"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.mayInstallOptionalDevice

- Kind: method
- Signature: (self, compactDescr, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.mayInstallTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "turretCompactDescr", 
      "gunCompactDescr", 
      "positionIndex", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.maySwapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.minHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.modifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.objectSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.onSiegeStateChanged

- Kind: method
- Signature: (self, siegeMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "siegeMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.prerequisites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newPhysic", 
      "styleName"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.rebuildAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.removeOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.rollingFriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.setCamouflage

- Kind: method
- Signature: (self, position, camouflageID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "camouflageID", 
      "startTime", 
      "durationDays"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.setPlayerEmblem

- Kind: method
- Signature: (self, position, emblemID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "emblemID", 
      "startTime", 
      "durationDays"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.setPlayerInscription

- Kind: method
- Signature: (self, position, inscriptionID, startTime, durationDays, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "position", 
      "inscriptionID", 
      "startTime", 
      "durationDays", 
      "color"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleDescriptor.shootExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleDescriptor"
}

### items.vehicles.VehicleDescriptor.swapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleList__readVehicleList", 
    "getCategories", 
    "getIDsByName", 
    "getIDsByVehName", 
    "getLevelByTypeCompDescr", 
    "getList", 
    "getTypeCompDescrsByLevel", 
    "isVehicleExisting", 
    "isVehicleExistingByCD", 
    "isVehicleExistingByType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.VehicleList._VehicleList__readVehicleList

- Kind: method
- Signature: (self, nation, section, xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleList", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "nation", 
      "section", 
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleList.getCategories

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleList", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "nationID", 
      "vehClass", 
      "level", 
      "excluded"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "", 
      "", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleList.getIDsByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleList.getIDsByVehName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleList.getLevelByTypeCompDescr

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleList.getList

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleList.getTypeCompDescrsByLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleList.isVehicleExisting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleList.isVehicleExistingByCD

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleList.isVehicleExistingByType

- Kind: method
- Signature: (self, nationID, vehicleTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleList", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nationID", 
      "vehicleTypeID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehiclePartName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "_IDX_TO_NAME", 
    "_NAME_TO_IDX", 
    "getIdx", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.VehiclePartName.getIdx

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehiclePartName", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehiclePartName.getName

- Kind: method
- Signature: (cls, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehiclePartName", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ANY", 
    "ctags", 
    "etags", 
    "fromString", 
    "match", 
    "matches", 
    "predicateAsSet", 
    "vtags"
  ], 
  "bases": [
    "items.vehicles.NoneVehicleSelector"
  ]
}

### items.vehicles.VehicleSelector.ctags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleSelector"
}

### items.vehicles.VehicleSelector.etags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleSelector"
}

### items.vehicles.VehicleSelector.fromString

- Kind: method
- Signature: (vstr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleSelector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vstr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleSelector.match

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleSelector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "excludedTags"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2972, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleSelector.matches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleSelector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeOrDescr", 
      "vehName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleSelector.predicateAsSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleSelector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "predicate", 
      "dom", 
      "fun"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleSelector.vtags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleSelector"
}

### items.vehicles.VehicleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 118, 
  "attribute_names": [
    "_VehicleType____checkPartMatchingTags", 
    "_VehicleType__checkMatchingTags", 
    "_VehicleType__collectDefaultUnlocks", 
    "_VehicleType__convertAndValidateUnlocksDescrs", 
    "_VehicleType__getActionsFromRole", 
    "_VehicleType__getClassFromTags", 
    "_VehicleType__getRoleFromTags", 
    "_defEmblem", 
    "_defEmblems", 
    "_prereqs", 
    "actions", 
    "actionsGroup", 
    "armorMaxHealth", 
    "autounlockedItems", 
    "balanceByClass", 
    "balanceByComponentLevels", 
    "baseColorID", 
    "builtins", 
    "camouflage", 
    "chassis", 
    "classTag", 
    "clientAdjustmentFactors", 
    "collisionEffectVelocities", 
    "compactDescr", 
    "creditsFactor", 
    "crewRoles", 
    "crewXpFactor", 
    "currentReadingVeh", 
    "customRoleSlotOptions", 
    "customizationNationID", 
    "damageByStaticsChances", 
    "damageStickersLodDist", 
    "defaultPlayerEmblemID", 
    "description", 
    "devices", 
    "effects", 
    "eliteByProgression", 
    "emblemsAlpha", 
    "emblemsLodDist", 
    "engines", 
    "extras", 
    "extrasDict", 
    "extrasProtection", 
    "freeXpFactor", 
    "fuelTanks", 
    "getGuns", 
    "getVehicleClass", 
    "hasAutoSiegeMode", 
    "hasCharge", 
    "hasCustomDefaultCamouflage", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "healthBurnPerSec", 
    "healthBurnPerSecLossFraction", 
    "heavyCollisionEffectVelocities", 
    "hullAimingParams", 
    "hulls", 
    "i18nInfo", 
    "id", 
    "innationID", 
    "installableComponents", 
    "invisibility", 
    "invisibilityDeltas", 
    "isCollectorVehicle", 
    "isCustomizationLocked", 
    "isDualgunVehicleType", 
    "isEliteByDefault", 
    "isEquipmentLocked", 
    "isOptionalDevicesLocked", 
    "isPremium", 
    "isRestoredWithStyle", 
    "isRotationStill", 
    "isWheeledVehicle", 
    "level", 
    "longDescriptionSpecial", 
    "mechanicsParams", 
    "mode", 
    "name", 
    "nationChangeGroupId", 
    "optDevsOverrides", 
    "overmatchMechanicsVer", 
    "postProgressionPricesOverrides", 
    "postProgressionTree", 
    "prefabs", 
    "premiumVehicleXPFactor", 
    "progressionDecalsOnly", 
    "radios", 
    "repaintParameters", 
    "repairCost", 
    "retrieveSectionToSave", 
    "rocketAccelerationParams", 
    "role", 
    "rollerExtras", 
    "saveCustomization", 
    "shortDescriptionSpecial", 
    "shortUserString", 
    "shouldStopEngineOnSiegeSwitch", 
    "siegeDeviceName", 
    "siegeModeParams", 
    "speedLimits", 
    "supplySlots", 
    "tags", 
    "tankmen", 
    "turrets", 
    "unlocks", 
    "unlocksDescrs", 
    "update", 
    "useHullZOffset", 
    "useHullZSize", 
    "userString", 
    "visualScript", 
    "xpFactor", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.VehicleType._VehicleType____checkPartMatchingTags

- Kind: method
- Signature: (self, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "part"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleType._VehicleType__checkMatchingTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleType._VehicleType__collectDefaultUnlocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleType._VehicleType__convertAndValidateUnlocksDescrs

- Kind: method
- Signature: (self, srcList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "srcList"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleType._VehicleType__getActionsFromRole

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "role"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleType._VehicleType__getClassFromTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleType._VehicleType__getRoleFromTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleType.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.getGuns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleType.getVehicleClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleType.innationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.isCustomizationLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.isEliteByDefault

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.isRestoredWithStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.progressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.retrieveSectionToSave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleType", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mainXmlPath", 
      "useSharedSections"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleType.saveCustomization

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleType", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleType.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.shortUserString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.shouldStopEngineOnSiegeSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.siegeDeviceName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleType.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 3710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.VehicleType.userString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleType"
}

### items.vehicles.VehicleValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleValue(vehicle_name, compact_descriptor, ctx, subsection)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compact_descriptor", 
    "ctx", 
    "subsection", 
    "vehicle_name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.vehicles.VehicleValue._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleValue", 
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

### items.vehicles.VehicleValue._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleValue object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleValue", 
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

### items.vehicles.VehicleValue._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleValue object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.vehicles.VehicleValue", 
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

### items.vehicles.VehicleValue.compact_descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleValue"
}

### items.vehicles.VehicleValue.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleValue"
}

### items.vehicles.VehicleValue.subsection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleValue"
}

### items.vehicles.VehicleValue.vehicle_name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicles.VehicleValue"
}

### items.vehicles.WGPickleSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "deserialize", 
    "rollbackSideEffects", 
    "serialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.ISerializer"
  ]
}

### items.vehicles.WGPickleSerializer.deserialize

- Kind: method
- Signature: (self, serializedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.WGPickleSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serializedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/serializers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.WGPickleSerializer.rollbackSideEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.WGPickleSerializer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/serializers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.WGPickleSerializer.serialize

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles.WGPickleSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/serializers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.WHEEL_SIZE_COEF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.vehicles._CHASSIS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._CUSTOMIZATION_EPOCH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._CUSTOMIZATION_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles._CacheSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate", 
    "deserialize", 
    "rollbackSideEffects", 
    "serialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.WGPickleSerializer"
  ]
}

### items.vehicles._CacheSerializer._validate

- Kind: method
- Signature: (actual, expected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles._CacheSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actual", 
      "expected"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._CacheSerializer.deserialize

- Kind: method
- Signature: (self, serializedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles._CacheSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serializedData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._CacheSerializer.rollbackSideEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles._CacheSerializer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._CacheSerializer.serialize

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicles._CacheSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._DEFAULT_HEALTH_BURN_PER_SEC_LOSS_FRACTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.vehicles._ENGINE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._EQUIPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._FUEL_TANK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._ITEM_STATUS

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

### items.vehicles._OPTIONALDEVICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._PREFAB_EFFECTS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles._RADIO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._SHELL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._TURRET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._VEHICLE_TYPE_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles._auxSerializingData

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### items.vehicles._collectComponents

- Kind: function
- Signature: (compactDescrs, compList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "compactDescrs", 
      "compList"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._collectReqItemsRecursively

- Kind: function
- Signature: (destSet, rootSet, reqItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "destSet", 
      "rootSet", 
      "reqItems"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._combineVehicleCompactDescr

- Kind: function
- Signature: (type, components, optionalDeviceSlots, optionalDevices, enhancements, emblemPositions, emblems, inscriptions, camouflages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "type", 
      "components", 
      "optionalDeviceSlots", 
      "optionalDevices", 
      "enhancements", 
      "emblemPositions", 
      "emblems", 
      "inscriptions", 
      "camouflages"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 12023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._copyPriceForItem

- Kind: function
- Signature: (sourceCompactDescr, destCompactDescr, itemNotInShop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "sourceCompactDescr", 
      "destCompactDescr", 
      "itemNotInShop"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._createCache

- Kind: function
- Signature: (preloadEverything, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "preloadEverything", 
      "step"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._createCacheClient

- Kind: function
- Signature: (preloadEverything, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "preloadEverything", 
      "step"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._deduceNamesFromTankXmlPath

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 12081, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._defaultLocalReader

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sharedItem", 
      "unlocksDescrs", 
      "parentItem"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._descrByID

- Kind: function
- Signature: (descrList, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descrList", 
      "id"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._extractNeededPrereqs

- Kind: function
- Signature: (prereqs, resourceNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prereqs", 
      "resourceNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._findDescrByID

- Kind: function
- Signature: (descrList, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descrList", 
      "id"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._g_prices

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### items.vehicles._getAmmoForGun

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gunDescr", 
      "defaultPortion"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._i

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.vehicles._joinCustomizationParams

- Kind: function
- Signature: (nationID, commonDescr, customDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "commonDescr", 
      "customDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._makeExtraNames

- Kind: function
- Signature: (tankmanNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankmanNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._name

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.vehicles._packIDAndDuration

- Kind: function
- Signature: (id, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "id", 
      "startTime", 
      "durationDays"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 12059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._parseFloatArrList

- Kind: function
- Signature: (ctx, sec, floatArrList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "sec", 
      "floatArrList"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._parseFloatList

- Kind: function
- Signature: (ctx, sec, floatList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "sec", 
      "floatList"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._parseSectionList

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "ctx", 
      "section", 
      "listItemParser", 
      "listSubSectionTag"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._provideMultipleExtras

- Kind: function
- Signature: (vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readAODecals

- Kind: function
- Signature: (xmlCtx, section, secname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "secname"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readAndRegisterDamageStickerTextureParams

- Kind: function
- Signature: (xmlCtx, section, stickerName, raiseError)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "stickerName", 
      "raiseError"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readArmor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "optional", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readArtefacts

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readAutoShootGun

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readAxleRiseParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "axleCount", 
      "hasSiegeMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readBrokenTrackLosses

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readBrokenWheelLosses

- Kind: function
- Signature: (xmlCtx, section, axleIsLeading, axleCanBeRised, wheelRiseHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "axleIsLeading", 
      "axleCanBeRised", 
      "wheelRiseHeight"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readBurnout

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readCamouflage

- Kind: function
- Signature: (xmlCtx, section, ids, groups, nationID, priceFactors, notInShops, idsRange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "ids", 
      "groups", 
      "nationID", 
      "priceFactors", 
      "notInShops", 
      "idsRange"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readCamouflageTilingSettings

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readCamouflageTilingType

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readCamouflageTilings

- Kind: function
- Signature: (xmlCtx, section, sectionName, defNationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sectionName", 
      "defNationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readChassis

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "item", 
      "unlocksDescrs", 
      "_", 
      "isWheeledVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readChassisEffectGroups

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9955, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readChassisLocals

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sharedItem", 
      "unlocksDescrs", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readClientAdjustmentFactors

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readClientAdjustmentSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "privateFactorName", 
      "publicFactorName", 
      "throwIfMissing"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readColor

- Kind: function
- Signature: (xmlCtx, section, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sectionName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readColors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sectionName", 
      "requiredSize"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readCommonConfig

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readComponents

- Kind: function
- Signature: (xmlPath, reader, nationID, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlPath", 
      "reader", 
      "nationID", 
      "itemTypeID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readCrew

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readCustomEffectGroups

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readCustomizableAreas

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readCustomization

- Kind: function
- Signature: (xmlPath, nationID, idsRange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlPath", 
      "nationID", 
      "idsRange"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readDamageByStaticsChances

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readDamageStickers

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readDeviceTypes

- Kind: function
- Signature: (xmlCtx, section, subsectionName, extrasDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "extrasDict"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readDrivenJoints

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readEffectGroups

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlPath", 
      "withSubgroups"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readEngine

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "item", 
      "unlocksDescrs", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readEngineLocal

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sharedItem", 
      "unlocksDescrs", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readExtraLocals

- Kind: function
- Signature: (vehType, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehType", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readExtrasProtection

- Kind: function
- Signature: (vehType, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehType", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readFakeGearBox

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readFakeTurretIndices

- Kind: function
- Signature: (xmlCtx, section, subsectionName, numTurrets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "numTurrets"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readFuelTank

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "item", 
      "unlocksDescrs", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGun

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "item", 
      "unlocksDescrs", 
      "_", 
      "multiGun"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGunBurst

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGunClip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "type"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "clip"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGunClipAutoreload

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGunControllableReload

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGunDualAccuracyParams

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGunDualGunParams

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGunLocals

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sharedItem", 
      "unlocksDescrs", 
      "turretCompactDescr", 
      "multiGun"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGunPitchConstraints

- Kind: function
- Signature: (xmlCtx, section, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "type"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGunPitchLimits

- Kind: function
- Signature: (xmlCtx, section, isLocal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "isLocal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGunPitchLimitsSiege

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGunShotDispersionFactors

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readGunTwinGunParams

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readHitTester

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "optional"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readHull

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readHullAimingParams

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readHullVariants

- Kind: function
- Signature: (xmlCtx, section, defHull, chassis, turrets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "defHull", 
      "chassis", 
      "turrets"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readIGRType

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readImpactParams

- Kind: function
- Signature: (xmlCtx, section, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "paramName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readImpactParamsLocal

- Kind: function
- Signature: (xmlCtx, section, paramName, originalParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "paramName", 
      "originalParams"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readInstallableComponents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "nationID", 
      "reader", 
      "localReader", 
      "cachedDescrs", 
      "cachedIDs", 
      "unlocksDescrs", 
      "parentItem"
    ], 
    "code_flags": 24651, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.vehicles._readItemMechanicsParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "item", 
      "mechanicsParams"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readLevel

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readMaterials

- Kind: function
- Signature: (xmlCtx, section, subsectionName, extrasDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "extrasDict"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readMechanicSubtypes

- Kind: function
- Signature: (xmlPath, mechanicSection, mechanicName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlPath", 
      "mechanicSection", 
      "mechanicName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readMultiGun

- Kind: function
- Signature: (xmlCtx, section, subsection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readMultiGunState

- Kind: function
- Signature: (xmlCtx, section, multiGun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "multiGun"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readMuzzleBrake

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readNationVehiclesByNames

- Kind: function
- Signature: (xmlCtx, section, sectionName, defNationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sectionName", 
      "defNationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readNations

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readOptDevsOverrides

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readPlayerEmblems

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readPlayerInscriptions

- Kind: function
- Signature: (xmlCtx, section, subsectionName, priceFactors, notInShops, idsRange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "priceFactors", 
      "notInShops", 
      "idsRange"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readPostProgressionPricesOverrides

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readPrefabEffect

- Kind: function
- Signature: (xmlCtx, section, subSectionName, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subSectionName", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readPriceForItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "compactDescr", 
      "prices"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readPriceForOperation

- Kind: function
- Signature: (xmlCtx, section, opType, opKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "opType", 
      "opKey"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readPriceForProgressionLvl

- Kind: function
- Signature: (compactDescr, lvls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "compactDescr", 
      "lvls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readPrimaryArmor

- Kind: function
- Signature: (xmlCtx, section, subsectionName, materials)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "materials"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readPrimaryArmorKinds

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readRadio

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "item", 
      "unlocksDescrs", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readRecoilEffectGroups

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readReloadEffectGroups

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readRepaintParams

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readRocketAccelerationParams

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readSecondaryGunID

- Kind: function
- Signature: (xmlCtx, section, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readShell

- Kind: function
- Signature: (xmlCtx, section, name, nationID, shellTypeID, icons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "name", 
      "nationID", 
      "shellTypeID", 
      "icons"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readShellLocal

- Kind: function
- Signature: (xmlCtx, section, originalShell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "originalShell"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readShells

- Kind: function
- Signature: (xmlPath, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlPath", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readShootImpulses

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readShot

- Kind: function
- Signature: (xmlCtx, section, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readShotEffectGroups

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readShotEffects

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readShotLocal

- Kind: function
- Signature: (xmlCtx, section, originalShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "originalShot"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readSiegeModeParams

- Kind: function
- Signature: (xmlCtx, section, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "vehType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readSteeringAngles

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "axleCount", 
      "lockAnglesRequired"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readTags

- Kind: function
- Signature: (xmlCtx, section, subsectionName, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "itemTypeName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/shared_readers.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readTrackBreakMode

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readTrackPairs

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readTurret

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "item", 
      "unlocksDescrs", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readTurretDetachmentEffects

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "defaultEffects"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readTurretLocals

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sharedItem", 
      "unlocksDescrs", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readUnlocks

- Kind: function
- Signature: (xmlCtx, section, subsectionName, unlocksDescrs, *requiredItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "unlocksDescrs"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9637, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.vehicles._readVehicleEffects

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "defaultEffects", 
      "useOverride"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readVehicleMechanics

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readVehicleRoles

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readXPhysics

- Kind: function
- Signature: (xmlCtx, section, subsectionName, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "type"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7068, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readXPhysicsClient

- Kind: function
- Signature: (xmlCtx, section, subsectionName, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "type"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readXPhysicsEditor

- Kind: function
- Signature: (xmlCtx, section, subsectionName, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "type"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._readXPhysicsMode

- Kind: function
- Signature: (xmlCtx, sec, subsectionName, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "sec", 
      "subsectionName", 
      "type"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7047, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._selectCrewExtras

- Kind: function
- Signature: (crewRoles, extrasDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "crewRoles", 
      "extrasDict"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._splitVehicleCompactDescr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "compactDescr", 
      "vehMode", 
      "vehType", 
      "onlyComponents"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._summPriceDiff

- Kind: function
- Signature: (price, priceAdd, priceSub)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "price", 
      "priceAdd", 
      "priceSub"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._tryParseFloatList

- Kind: function
- Signature: (ctx, sec, nameList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "sec", 
      "nameList"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._unpackIDAndDuration

- Kind: function
- Signature: (cd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cd"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 12066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._validateBrokenTrackLosses

- Kind: function
- Signature: (xmlCtx, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "vehType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._validateMinMaxPitchLimits

- Kind: function
- Signature: (firstLimit, secondLimit, isGreater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "firstLimit", 
      "secondLimit", 
      "isGreater"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._validatePitchLimits

- Kind: function
- Signature: (xmlCtx, subsectionName, pitchLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "subsectionName", 
      "pitchLimits"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._vehicleValues

- Kind: function
- Signature: (xmlCtx, section, sectionName, defNationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sectionName", 
      "defNationID"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeAODecals

- Kind: function
- Signature: (decalsList, section, secname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "decalsList", 
      "section", 
      "secname"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeArmor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "armor", 
      "section", 
      "materialData", 
      "primaryArmor"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeCamouflageSettings

- Kind: function
- Signature: (section, sectionName, camouflage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "section", 
      "sectionName", 
      "camouflage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeChassis

- Kind: function
- Signature: (item, section, sharedSections, materialData, parentName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "item", 
      "section", 
      "sharedSections", 
      "materialData", 
      "parentName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeCustomizableAreas

- Kind: function
- Signature: (cItems, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cItems", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeDrivenJoints

- Kind: function
- Signature: (newItems, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "newItems", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeDualGun

- Kind: function
- Signature: (item, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeGun

- Kind: function
- Signature: (item, section, sharedSections, materialData, parentName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "item", 
      "section", 
      "sharedSections", 
      "materialData", 
      "parentName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeGunEffectName

- Kind: function
- Signature: (item, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeGunPitch

- Kind: function
- Signature: (pitchLimit, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "pitchLimit", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeGunPitchLimits

- Kind: function
- Signature: (pitchLimits, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pitchLimits", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 8392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeHitTester

- Kind: function
- Signature: (hitTesterManager, xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "hitTesterManager", 
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeHullVariants

- Kind: function
- Signature: (hulls, section, materialData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "hulls", 
      "section", 
      "materialData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeHulls

- Kind: function
- Signature: (hulls, section, materialData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "hulls", 
      "section", 
      "materialData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeInstallableComponents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "components", 
      "section", 
      "subsectionName", 
      "writer", 
      "cachedIDs", 
      "sharedSections", 
      "materialData", 
      "parentName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeMechanics

- Kind: function
- Signature: (item, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeMechanicsSecondaryGun

- Kind: function
- Signature: (mechanic, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mechanic", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeMultiGun

- Kind: function
- Signature: (item, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeSecondaryGunPrefabs

- Kind: function
- Signature: (item, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeTurret

- Kind: function
- Signature: (item, section, sharedSections, materialData, parentName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "item", 
      "section", 
      "sharedSections", 
      "materialData", 
      "parentName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._writeXPhysicsDetailed

- Kind: function
- Signature: (xphysicsDetailed, xphysicsXml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xphysicsDetailed", 
      "xphysicsXml"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._xphysicsParseChassis

- Kind: function
- Signature: (type, ctx, sec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "type", 
      "ctx", 
      "sec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._xphysicsParseChassisClient

- Kind: function
- Signature: (ctx, sec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ctx", 
      "sec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._xphysicsParseEngine

- Kind: function
- Signature: (ctx, sec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ctx", 
      "sec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._xphysicsParseEngineClient

- Kind: function
- Signature: (ctx, sec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ctx", 
      "sec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._xphysicsParseGround

- Kind: function
- Signature: (ctx, sec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ctx", 
      "sec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._xphysicsParseGroundClient

- Kind: function
- Signature: (ctx, sec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ctx", 
      "sec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7082, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._xphysicsParseWheeledChassis

- Kind: function
- Signature: (type, ctx, sec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "type", 
      "ctx", 
      "sec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._xphysicsParseWheeledChassisClient

- Kind: function
- Signature: (ctx, sec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ctx", 
      "sec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles._xphysicsReadSwingCompensator

- Kind: function
- Signature: (ctx, sec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ctx", 
      "sec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 6866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.addArtefactsPostloadCallback

- Kind: function
- Signature: (callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.applyDescrModifyAttrs

- Kind: function
- Signature: (vehDescr, modifiersList, filter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehDescr", 
      "modifiersList", 
      "filter"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.areOptDevicesLayoutsEqual

- Kind: function
- Signature: (oldDevicesObjs, newDevicesCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "oldDevicesObjs", 
      "newDevicesCDs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 12095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.atan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

atan(x)

Return the arc tangent (measured in radians) of x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "atan(x)\n\nReturn the arc tangent (measured in radians) of x.", 
    "kind": "native_callable"
  }
}

### items.vehicles.cachedFloat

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
    "filename": "scripts/common/items/_xml.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicles.cachedFloatTuple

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
    "filename": "scripts/common/items/_xml.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicles.cached_property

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

### items.vehicles.calculateCarryingTriangles

- Kind: function
- Signature: (carryingPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "carryingPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.ceilTo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "num", 
      "decimals", 
      "epsilon"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0.0004"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.cos

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cos(x)

Return the cosine of x (measured in radians).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cos(x)\n\nReturn the cosine of x (measured in radians).", 
    "kind": "native_callable"
  }
}

### items.vehicles.createBBoxManagerForModels

- Kind: function
- Signature: (hitTesterManagers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hitTesterManagers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.customizationLambda

- Kind: function
- Signature: (cType, compTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cType", 
      "compTypeID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.decodeEnum

- Kind: function
- Signature: (value, enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "enum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.defaultVehicleAttributeFactors

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.defaultdict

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
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### items.vehicles.degrees

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

degrees(x)

Convert angle x from radians to degrees.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "degrees(x)\n\nConvert angle x from radians to degrees.", 
    "kind": "native_callable"
  }
}

### items.vehicles.findAmmoIndexByCompactDescr

- Kind: function
- Signature: (ammo, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ammo", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 12087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.g_list

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_VehicleList__typeCompDescrsByLevel", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_VehicleList__ids", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_VehicleList__nations", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_VehicleList__typeCompDescrToLevel", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_VehicleList__categories", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "items.vehicles.VehicleList"
}

### items.vehicles.getActionsByRole

- Kind: function
- Signature: (role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "role"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getActiveModifications

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "actionCDs", 
      "vppCache", 
      "postProgressionTree"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getBuiltinEqsForVehicle

- Kind: function
- Signature: (vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getDefaultAmmoForGun

- Kind: function
- Signature: (gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gunDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getDirectionAndFormFactorTags

- Kind: function
- Signature: (slotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slotParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/customization_slot_tags_validator.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getEmptyAmmoForGun

- Kind: function
- Signature: (gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gunDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getEquipmentByName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getEquipmentIdsFromAmmoIter

- Kind: function
- Signature: (ammo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ammo"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getItemByCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getPriceForItemDescr

- Kind: function
- Signature: (itemDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getRolesActions

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getShellByName

- Kind: function
- Signature: (name, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "nation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getSpecificAmmoForGun

- Kind: function
- Signature: (gunDescr, ammoProperties)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gunDescr", 
      "ammoProperties"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getUniformAmmoForGun

- Kind: function
- Signature: (gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gunDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getUnlocksSources

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getVehicleClass

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getVehicleClassFromVehicleType

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getVehicleType

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.getVehicleTypeCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.hasAnyOfTags

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehTypeCD", 
      "tags"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.importClass

- Kind: function
- Signature: (classPath, defaultMod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "classPath", 
      "defaultMod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.init

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "preloadEverything", 
      "pricesToCollect", 
      "step"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "intern(string) -> string\n\n``Intern'' the given string.  This enters the string in the (global)\ntable of interned strings whose purpose is to speed up dictionary lookups.\nReturn the string itself or the previously interned string object with the\nsame value.", 
    "kind": "native_callable"
  }
}

### items.vehicles.isItemWithCompactDescrExist

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.isRestorable

- Kind: function
- Signature: (vehTypeCD, gameParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehTypeCD", 
      "gameParams"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.isShellSuitableForGun

- Kind: function
- Signature: (shellCompactDescr, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shellCompactDescr", 
      "gunDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.isVehicleDescr

- Kind: function
- Signature: (descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.isVehicleTypeCompactDescr

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.isnan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isnan(x) -> bool

Check if float x is not a number (NaN).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isnan(x) -> bool\n\nCheck if float x is not a number (NaN).", 
    "kind": "native_callable"
  }
}

### items.vehicles.json_vehicle_reader

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### items.vehicles.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### items.vehicles.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### items.vehicles.lru_cache

- Kind: function
- Signature: (maxsize=100, typed=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "maxsize", 
      "typed"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "100", 
      "False"
    ], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.makeCompactDescrBy

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.vehicles.makeIntCompactDescrByID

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

### items.vehicles.makeMultiExtraNameTemplate

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 7458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.makeOutfitCD

- Kind: function
- Signature: (outfitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "outfitData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.makeVehicleTypeByName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.makeVehicleTypeCompDescrByName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.namedtuple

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

### items.vehicles.onCollectAttributes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "total", 
      "modifiersList", 
      "attrPrefix", 
      "asAggregated", 
      "filter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/attributes_helpers.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.packByte

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/struct_helpers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.parseVehicleCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.pi

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.vehicles.processPostLoadArtefacts

- Kind: function
- Signature: (objsByIDs, idsByNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "objsByIDs", 
      "idsByNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 10512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.radians

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

radians(x)

Convert angle x from degrees to radians.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "radians(x)\n\nConvert angle x from degrees to radians.", 
    "kind": "native_callable"
  }
}

### items.vehicles.readKpi

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.readModifiers

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/attributes_helpers.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.readProtectedModules

- Kind: function
- Signature: (xmlCtx, section, subsection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 9123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.reinstallOptionalDevices

- Kind: function
- Signature: (vehDescr, newDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehDescr", 
      "newDevices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 12101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.reload

- Kind: function
- Signature: (full=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "full"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.selectBestHull

- Kind: function
- Signature: (hulls, turretIDs, chassisID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "hulls", 
      "turretIDs", 
      "chassisID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 11868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.stripCustomizationFromVehicleCompactDescr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "compactDescr", 
      "stripEmblems", 
      "stripInscriptions", 
      "stripCamouflages", 
      "keepInfinite"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "True", 
      "False"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.stripOptionalDeviceFromVehicleCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.stripPrivateInfoFromVehicleCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.tan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

tan(x)

Return the tangent of x (measured in radians).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "tan(x)\n\nReturn the tangent of x (measured in radians).", 
    "kind": "native_callable"
  }
}

### items.vehicles.unpackByte

- Kind: function
- Signature: (char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "char"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/struct_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.vehicleAttributeFactors

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicles.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.vehicles.viewkeys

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
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.vehicles.viewvalues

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

### items.vehicles.with_metaclass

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

### items.vehicles.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicles.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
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

- items.vehicles.ApplyArea — DECLARES_METHOD → items.vehicles.ApplyArea.getAppliedCount (Runtime class dictionary)
- items.vehicles.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers._initFromConfig (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers._initFromDescr (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.descr (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.domain (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.get (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.getConstantsModification (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.getVehicleModification (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.haveDomain (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.haveScope (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.id (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.retrieveDescr (Runtime class dictionary)
- items.vehicles.BattleModifiers — DECLARES_METHOD → items.vehicles.BattleModifiers.scope (Runtime class dictionary)
- items.vehicles.BattleModifiers — INHERITS → battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- items.vehicles.BattleModifiers — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- items.vehicles.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- items.vehicles.BoundingBoxManager — DECLARES_METHOD → items.vehicles.BoundingBoxManager.setStatus (Runtime class dictionary)
- items.vehicles.BoundingBoxManager — DECLARES_PROPERTY → items.vehicles.BoundingBoxManager.activeBBox (Runtime property descriptor)
- items.vehicles.BoundingBoxManager — DECLARES_PROPERTY → items.vehicles.BoundingBoxManager.crashedBBox (Runtime property descriptor)
- items.vehicles.BoundingBoxManager — DECLARES_PROPERTY → items.vehicles.BoundingBoxManager.normalBBox (Runtime property descriptor)
- items.vehicles.BoundingBoxManager — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.BurnoutAnimationConfig — DECLARES_METHOD → items.vehicles.BurnoutAnimationConfig._asdict (Runtime class dictionary)
- items.vehicles.BurnoutAnimationConfig — DECLARES_METHOD → items.vehicles.BurnoutAnimationConfig._make (Runtime class dictionary)
- items.vehicles.BurnoutAnimationConfig — DECLARES_METHOD → items.vehicles.BurnoutAnimationConfig._replace (Runtime class dictionary)
- items.vehicles.BurnoutAnimationConfig — DECLARES_PROPERTY → items.vehicles.BurnoutAnimationConfig.accumImpulseMag (Runtime property descriptor)
- items.vehicles.BurnoutAnimationConfig — DECLARES_PROPERTY → items.vehicles.BurnoutAnimationConfig.dischargeImpulseMag (Runtime property descriptor)
- items.vehicles.BurnoutAnimationConfig — DECLARES_PROPERTY → items.vehicles.BurnoutAnimationConfig.timeToAccumImpulse (Runtime property descriptor)
- items.vehicles.BurnoutAnimationConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache._Cache__getList (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache._Cache__loadOptionalDevices (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache._Cache__readNation (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache._readModulesLists (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.chassis (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.chassisIDs (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.clearPrereqs (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.customization (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.customization20 (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.engineIDs (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.engines (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.equipmentCDsByTags (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.equipmentIDs (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.equipments (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.exhaustEffect (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.fuelTankIDs (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.fuelTanks (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.getCamouflageBonusDelta (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.getEquipmentByName (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.getGunRecoilEffects (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.getOptionalDeviceByName (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.getVehicleEffect (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.getVehicles (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.gunIDs (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.guns (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.optionalDeviceIDs (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.optionalDevices (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.playerEmblems (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.postProgression (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.radioIDs (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.radios (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.roles (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.shellIDs (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.shells (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.supplySlots (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.supplySlotsStorage (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.turretIDs (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.turrets (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_METHOD → items.vehicles.Cache.vehicle (Runtime class dictionary)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache._customEffects (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache._gunRecoilEffects (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache._gunReloadEffects (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache._turretDetachmentEffects (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache._vehicleEffects (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache.commonConfig (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache.damageStickers (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache.defaultPrefabEffects (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache.exhaustEffects (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache.gunEffects (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache.moduleKind (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache.prefabEffects (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache.requestOncePrereqs (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache.shotEffects (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache.shotEffectsIndexes (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache.shotEffectsNames (Runtime property descriptor)
- items.vehicles.Cache — DECLARES_PROPERTY → items.vehicles.Cache.vehicleMechanics (Runtime property descriptor)
- items.vehicles.Cache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.CamouflageTilingType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.CollectorVehicleConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_METHOD → items.vehicles.CompositeVehicleDescriptor._CompositeVehicleDescriptor__installGun (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_METHOD → items.vehicles.CompositeVehicleDescriptor.installComponent (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_METHOD → items.vehicles.CompositeVehicleDescriptor.installEnhancements (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_METHOD → items.vehicles.CompositeVehicleDescriptor.installModifications (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_METHOD → items.vehicles.CompositeVehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_METHOD → items.vehicles.CompositeVehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_METHOD → items.vehicles.CompositeVehicleDescriptor.installTurret (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_METHOD → items.vehicles.CompositeVehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_METHOD → items.vehicles.CompositeVehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_METHOD → items.vehicles.CompositeVehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_PROPERTY → items.vehicles.CompositeVehicleDescriptor.currentDescr (Runtime property descriptor)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_PROPERTY → items.vehicles.CompositeVehicleDescriptor.defaultVehicleDescr (Runtime property descriptor)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_PROPERTY → items.vehicles.CompositeVehicleDescriptor.siegeVehicleDescr (Runtime property descriptor)
- items.vehicles.CompositeVehicleDescriptor — DECLARES_PROPERTY → items.vehicles.CompositeVehicleDescriptor.vehicleMode (Runtime property descriptor)
- items.vehicles.CompositeVehicleDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.CustomEffectsDescriptor — DECLARES_METHOD → items.vehicles.CustomEffectsDescriptor.create (Runtime class dictionary)
- items.vehicles.CustomEffectsDescriptor — DECLARES_METHOD → items.vehicles.CustomEffectsDescriptor.destroy (Runtime class dictionary)
- items.vehicles.CustomEffectsDescriptor — DECLARES_METHOD → items.vehicles.CustomEffectsDescriptor.getActiveEffects (Runtime class dictionary)
- items.vehicles.CustomEffectsDescriptor — DECLARES_METHOD → items.vehicles.CustomEffectsDescriptor.getDescriptor (Runtime class dictionary)
- items.vehicles.CustomEffectsDescriptor — DECLARES_PROPERTY → items.vehicles.CustomEffectsDescriptor.effects (Runtime property descriptor)
- items.vehicles.CustomEffectsDescriptor — INHERITS → CustomEffect.EffectDescriptorBase (Runtime class __bases__)
- items.vehicles.DefaultDict — INHERITS → collections.defaultdict (Runtime class __bases__)
- items.vehicles.DefaultDict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.vehicles.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.vehicles.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.vehicles.EmblemSlot — DECLARES_METHOD → items.vehicles.EmblemSlot._asdict (Runtime class dictionary)
- items.vehicles.EmblemSlot — DECLARES_METHOD → items.vehicles.EmblemSlot._make (Runtime class dictionary)
- items.vehicles.EmblemSlot — DECLARES_METHOD → items.vehicles.EmblemSlot._replace (Runtime class dictionary)
- items.vehicles.EmblemSlot — DECLARES_PROPERTY → items.vehicles.EmblemSlot.emblemId (Runtime property descriptor)
- items.vehicles.EmblemSlot — DECLARES_PROPERTY → items.vehicles.EmblemSlot.hideIfDamaged (Runtime property descriptor)
- items.vehicles.EmblemSlot — DECLARES_PROPERTY → items.vehicles.EmblemSlot.isMirrored (Runtime property descriptor)
- items.vehicles.EmblemSlot — DECLARES_PROPERTY → items.vehicles.EmblemSlot.isUVProportional (Runtime property descriptor)
- items.vehicles.EmblemSlot — DECLARES_PROPERTY → items.vehicles.EmblemSlot.rayEnd (Runtime property descriptor)
- items.vehicles.EmblemSlot — DECLARES_PROPERTY → items.vehicles.EmblemSlot.rayStart (Runtime property descriptor)
- items.vehicles.EmblemSlot — DECLARES_PROPERTY → items.vehicles.EmblemSlot.rayUp (Runtime property descriptor)
- items.vehicles.EmblemSlot — DECLARES_PROPERTY → items.vehicles.EmblemSlot.size (Runtime property descriptor)
- items.vehicles.EmblemSlot — DECLARES_PROPERTY → items.vehicles.EmblemSlot.type (Runtime property descriptor)
- items.vehicles.EmblemSlot — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.vehicles.EnhancementItem — DECLARES_METHOD → items.vehicles.EnhancementItem.applyFactor (Runtime class dictionary)
- items.vehicles.EnhancementItem — DECLARES_METHOD → items.vehicles.EnhancementItem.getOpIndex (Runtime class dictionary)
- items.vehicles.EnhancementItem — DECLARES_METHOD → items.vehicles.EnhancementItem.getOpName (Runtime class dictionary)
- items.vehicles.EnhancementItem — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.ExhaustEffectDescriptor — DECLARES_METHOD → items.vehicles.ExhaustEffectDescriptor.create (Runtime class dictionary)
- items.vehicles.ExhaustEffectDescriptor — DECLARES_METHOD → items.vehicles.ExhaustEffectDescriptor.getActiveEffects (Runtime class dictionary)
- items.vehicles.ExhaustEffectDescriptor — DECLARES_PROPERTY → items.vehicles.ExhaustEffectDescriptor.descriptors (Runtime property descriptor)
- items.vehicles.ExhaustEffectDescriptor — INHERITS → CustomEffect.EffectDescriptorBase (Runtime class __bases__)
- items.vehicles.FrozenSet — INHERITS → __builtin__.frozenset (Runtime class __bases__)
- items.vehicles.FrozenSet — INHERITS → typing.AbstractSet (Runtime class __bases__)
- items.vehicles.Generator — INHERITS → typing.Iterator (Runtime class __bases__)
- items.vehicles.GunInstallationSlot — DECLARES_METHOD → items.vehicles.GunInstallationSlot._GunInstallationSlot__collectObjectSlots (Runtime class dictionary)
- items.vehicles.GunInstallationSlot — DECLARES_METHOD → items.vehicles.GunInstallationSlot.getPartSlotNameByIndex (Runtime class dictionary)
- items.vehicles.GunInstallationSlot — DECLARES_METHOD → items.vehicles.GunInstallationSlot.getSlotPrefabs (Runtime class dictionary)
- items.vehicles.GunInstallationSlot — DECLARES_METHOD → items.vehicles.GunInstallationSlot.isMainInstallation (Runtime class dictionary)
- items.vehicles.GunInstallationSlot — DECLARES_METHOD → items.vehicles.GunInstallationSlot.isMainInstallationIndex (Runtime class dictionary)
- items.vehicles.GunInstallationSlot — DECLARES_PROPERTY → items.vehicles.GunInstallationSlot.objectSlots (Runtime property descriptor)
- items.vehicles.GunInstallationSlot — DECLARES_PROPERTY → items.vehicles.GunInstallationSlot.partSlotName (Runtime property descriptor)
- items.vehicles.GunInstallationSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.HighExplosiveImpactParams — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.HighExplosiveImpact — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.HitTesterManager — DECLARES_METHOD → items.vehicles.HitTesterManager._HitTesterManager__createHitTester (Runtime class dictionary)
- items.vehicles.HitTesterManager — DECLARES_METHOD → items.vehicles.HitTesterManager.initHitTesters (Runtime class dictionary)
- items.vehicles.HitTesterManager — DECLARES_METHOD → items.vehicles.HitTesterManager.loadHitTesters (Runtime class dictionary)
- items.vehicles.HitTesterManager — DECLARES_METHOD → items.vehicles.HitTesterManager.save (Runtime class dictionary)
- items.vehicles.HitTesterManager — DECLARES_METHOD → items.vehicles.HitTesterManager.setStatus (Runtime class dictionary)
- items.vehicles.HitTesterManager — DECLARES_PROPERTY → items.vehicles.HitTesterManager.activeHitTester (Runtime property descriptor)
- items.vehicles.HitTesterManager — DECLARES_PROPERTY → items.vehicles.HitTesterManager.crashedModelHitTester (Runtime property descriptor)
- items.vehicles.HitTesterManager — DECLARES_PROPERTY → items.vehicles.HitTesterManager.modelHitTester (Runtime property descriptor)
- items.vehicles.HitTesterManager — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices._tuplePrice (Runtime class dictionary)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices.copy (Runtime class dictionary)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices.get (Runtime class dictionary)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices.getCrystalPrice (Runtime class dictionary)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices.getPrice (Runtime class dictionary)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices.getPrices (Runtime class dictionary)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices.getSpecialItemPrices (Runtime class dictionary)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices.hasPriceIn (Runtime class dictionary)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices.intersect (Runtime class dictionary)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices.items (Runtime class dictionary)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices.override (Runtime class dictionary)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices.tryGetPrice (Runtime class dictionary)
- items.vehicles.ItemsPrices — DECLARES_METHOD → items.vehicles.ItemsPrices.update (Runtime class dictionary)
- items.vehicles.ItemsPrices — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.LevelsFactor — DECLARES_METHOD → items.vehicles.LevelsFactor._readFactorValues (Runtime class dictionary)
- items.vehicles.LevelsFactor — DECLARES_METHOD → items.vehicles.LevelsFactor.applyLevelToAttrsDict (Runtime class dictionary)
- items.vehicles.LevelsFactor — DECLARES_METHOD → items.vehicles.LevelsFactor.getActiveValue (Runtime class dictionary)
- items.vehicles.LevelsFactor — DECLARES_METHOD → items.vehicles.LevelsFactor.readLevelsFactor (Runtime class dictionary)
- items.vehicles.LevelsFactor — DECLARES_METHOD → items.vehicles.LevelsFactor.readTypelessLevelsFactor (Runtime class dictionary)
- items.vehicles.LevelsFactor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.List — INHERITS → __builtin__.list (Runtime class __bases__)
- items.vehicles.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- items.vehicles.ModifiersContext — DECLARES_PROPERTY → items.vehicles.ModifiersContext.modificationCtx (Runtime property descriptor)
- items.vehicles.ModifiersContext — DECLARES_PROPERTY → items.vehicles.ModifiersContext.modifiers (Runtime property descriptor)
- items.vehicles.ModifiersContext — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- items.vehicles.ModuleKind — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.MultiGunInstance — DECLARES_METHOD → items.vehicles.MultiGunInstance._asdict (Runtime class dictionary)
- items.vehicles.MultiGunInstance — DECLARES_METHOD → items.vehicles.MultiGunInstance._make (Runtime class dictionary)
- items.vehicles.MultiGunInstance — DECLARES_METHOD → items.vehicles.MultiGunInstance._replace (Runtime class dictionary)
- items.vehicles.MultiGunInstance — DECLARES_PROPERTY → items.vehicles.MultiGunInstance.gunFire (Runtime property descriptor)
- items.vehicles.MultiGunInstance — DECLARES_PROPERTY → items.vehicles.MultiGunInstance.node (Runtime property descriptor)
- items.vehicles.MultiGunInstance — DECLARES_PROPERTY → items.vehicles.MultiGunInstance.position (Runtime property descriptor)
- items.vehicles.MultiGunInstance — DECLARES_PROPERTY → items.vehicles.MultiGunInstance.shotOffset (Runtime property descriptor)
- items.vehicles.MultiGunInstance — DECLARES_PROPERTY → items.vehicles.MultiGunInstance.shotPosition (Runtime property descriptor)
- items.vehicles.MultiGunInstance — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.vehicles.MultiGun — DECLARES_METHOD → items.vehicles.MultiGun._asdict (Runtime class dictionary)
- items.vehicles.MultiGun — DECLARES_METHOD → items.vehicles.MultiGun._make (Runtime class dictionary)
- items.vehicles.MultiGun — DECLARES_METHOD → items.vehicles.MultiGun._replace (Runtime class dictionary)
- items.vehicles.MultiGun — DECLARES_PROPERTY → items.vehicles.MultiGun.gunFire (Runtime property descriptor)
- items.vehicles.MultiGun — DECLARES_PROPERTY → items.vehicles.MultiGun.node (Runtime property descriptor)
- items.vehicles.MultiGun — DECLARES_PROPERTY → items.vehicles.MultiGun.position (Runtime property descriptor)
- items.vehicles.MultiGun — DECLARES_PROPERTY → items.vehicles.MultiGun.shotOffset (Runtime property descriptor)
- items.vehicles.MultiGun — DECLARES_PROPERTY → items.vehicles.MultiGun.shotPosition (Runtime property descriptor)
- items.vehicles.MultiGun — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.vehicles.NoneVehicleSelector — DECLARES_METHOD → items.vehicles.NoneVehicleSelector.match (Runtime class dictionary)
- items.vehicles.NoneVehicleSelector — DECLARES_METHOD → items.vehicles.NoneVehicleSelector.matches (Runtime class dictionary)
- items.vehicles.NoneVehicleSelector — INHERITS → __builtin__.list (Runtime class __bases__)
- items.vehicles.PostProgressionCache — DECLARES_METHOD → items.vehicles.PostProgressionCache._readItems (Runtime class dictionary)
- items.vehicles.PostProgressionCache — DECLARES_METHOD → items.vehicles.PostProgressionCache._readPrices (Runtime class dictionary)
- items.vehicles.PostProgressionCache — DECLARES_METHOD → items.vehicles.PostProgressionCache.getAction (Runtime class dictionary)
- items.vehicles.PostProgressionCache — DECLARES_METHOD → items.vehicles.PostProgressionCache.getChildActions (Runtime class dictionary)
- items.vehicles.PostProgressionCache — DECLARES_METHOD → items.vehicles.PostProgressionCache.getModificationByName (Runtime class dictionary)
- items.vehicles.PostProgressionCache — DECLARES_PROPERTY → items.vehicles.PostProgressionCache.featureIDs (Runtime property descriptor)
- items.vehicles.PostProgressionCache — DECLARES_PROPERTY → items.vehicles.PostProgressionCache.features (Runtime property descriptor)
- items.vehicles.PostProgressionCache — DECLARES_PROPERTY → items.vehicles.PostProgressionCache.modificationIDs (Runtime property descriptor)
- items.vehicles.PostProgressionCache — DECLARES_PROPERTY → items.vehicles.PostProgressionCache.modifications (Runtime property descriptor)
- items.vehicles.PostProgressionCache — DECLARES_PROPERTY → items.vehicles.PostProgressionCache.pairIDs (Runtime property descriptor)
- items.vehicles.PostProgressionCache — DECLARES_PROPERTY → items.vehicles.PostProgressionCache.pairs (Runtime property descriptor)
- items.vehicles.PostProgressionCache — DECLARES_PROPERTY → items.vehicles.PostProgressionCache.prices (Runtime property descriptor)
- items.vehicles.PostProgressionCache — DECLARES_PROPERTY → items.vehicles.PostProgressionCache.treeIDs (Runtime property descriptor)
- items.vehicles.PostProgressionCache — DECLARES_PROPERTY → items.vehicles.PostProgressionCache.trees (Runtime property descriptor)
- items.vehicles.PostProgressionCache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.PrefabEffects — DECLARES_METHOD → items.vehicles.PrefabEffects._asdict (Runtime class dictionary)
- items.vehicles.PrefabEffects — DECLARES_METHOD → items.vehicles.PrefabEffects._make (Runtime class dictionary)
- items.vehicles.PrefabEffects — DECLARES_METHOD → items.vehicles.PrefabEffects._replace (Runtime class dictionary)
- items.vehicles.PrefabEffects — DECLARES_PROPERTY → items.vehicles.PrefabEffects.decals (Runtime property descriptor)
- items.vehicles.PrefabEffects — DECLARES_PROPERTY → items.vehicles.PrefabEffects.gun (Runtime property descriptor)
- items.vehicles.PrefabEffects — DECLARES_PROPERTY → items.vehicles.PrefabEffects.shot (Runtime property descriptor)
- items.vehicles.PrefabEffects — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.vehicles.ProjectionDecalMatchingTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.RandomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.ResMgr — DECLARES_METHOD → items.vehicles.ResMgr.addToCache (Runtime class dictionary)
- items.vehicles.ResMgr — DECLARES_METHOD → items.vehicles.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- items.vehicles.ResMgr — DECLARES_METHOD → items.vehicles.ResMgr.isInCache (Runtime class dictionary)
- items.vehicles.ResMgr — DECLARES_METHOD → items.vehicles.ResMgr.openSection (Runtime class dictionary)
- items.vehicles.ResMgr — DECLARES_METHOD → items.vehicles.ResMgr.purge (Runtime class dictionary)
- items.vehicles.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.SHELL_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.SelectorDescFactory — DECLARES_METHOD → items.vehicles.SelectorDescFactory.create (Runtime class dictionary)
- items.vehicles.SelectorDescFactory — DECLARES_METHOD → items.vehicles.SelectorDescFactory.initFactory (Runtime class dictionary)
- items.vehicles.SelectorDescFactory — DECLARES_METHOD → items.vehicles.SelectorDescFactory.readEffectLists (Runtime class dictionary)
- items.vehicles.SelectorDescFactory — DECLARES_METHOD → items.vehicles.SelectorDescFactory.readNodes (Runtime class dictionary)
- items.vehicles.SelectorDescFactory — DECLARES_METHOD → items.vehicles.SelectorDescFactory.releseFactory (Runtime class dictionary)
- items.vehicles.SelectorDescFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- items.vehicles.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- items.vehicles.ShootImpulseApplicationPoint — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.vehicles.SupplySlotsStorageCache — DECLARES_METHOD → items.vehicles.SupplySlotsStorageCache.getStorage (Runtime class dictionary)
- items.vehicles.SupplySlotsStorageCache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.SupplySlotsStorage — DECLARES_METHOD → items.vehicles.SupplySlotsStorage._checkRestrictions (Runtime class dictionary)
- items.vehicles.SupplySlotsStorage — DECLARES_METHOD → items.vehicles.SupplySlotsStorage.checkLayoutCompatibility (Runtime class dictionary)
- items.vehicles.SupplySlotsStorage — DECLARES_METHOD → items.vehicles.SupplySlotsStorage.getAmountForType (Runtime class dictionary)
- items.vehicles.SupplySlotsStorage — DECLARES_METHOD → items.vehicles.SupplySlotsStorage.getSlotByIdxInItemType (Runtime class dictionary)
- items.vehicles.SupplySlotsStorage — DECLARES_METHOD → items.vehicles.SupplySlotsStorage.getSlotIDsByType (Runtime class dictionary)
- items.vehicles.SupplySlotsStorage — DECLARES_PROPERTY → items.vehicles.SupplySlotsStorage.slotIDs (Runtime property descriptor)
- items.vehicles.SupplySlotsStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.TrackBreakMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- items.vehicles.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.vehicles.VEHICLE_SIEGE_STATE — DECLARES_METHOD → items.vehicles.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- items.vehicles.VEHICLE_SIEGE_STATE — DECLARES_METHOD → items.vehicles.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- items.vehicles.VEHICLE_SIEGE_STATE — DECLARES_METHOD → items.vehicles.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.angle (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.cross2D (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.distSqrTo (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.distTo (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.dot (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.flatDistSqrTo (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.flatDistTo (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.getVector (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.isFinite (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.list (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.normalise (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.scale (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.set (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.setPitchYaw (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.setVector (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.signedAngle (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_METHOD → items.vehicles.Vector2.tuple (Runtime class dictionary)
- items.vehicles.Vector2 — DECLARES_PROPERTY → items.vehicles.Vector2.isReference (Runtime property descriptor)
- items.vehicles.Vector2 — DECLARES_PROPERTY → items.vehicles.Vector2.length (Runtime property descriptor)
- items.vehicles.Vector2 — DECLARES_PROPERTY → items.vehicles.Vector2.lengthSquared (Runtime property descriptor)
- items.vehicles.Vector2 — DECLARES_PROPERTY → items.vehicles.Vector2.x (Runtime property descriptor)
- items.vehicles.Vector2 — DECLARES_PROPERTY → items.vehicles.Vector2.y (Runtime property descriptor)
- items.vehicles.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.angle (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.cross2D (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.distSqrTo (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.distTo (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.dot (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.flatDistSqrTo (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.flatDistTo (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.getVector (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.isFinite (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.isZero (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.list (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.normalise (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.scale (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.set (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.setPitchYaw (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.setVector (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.signedAngle (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_METHOD → items.vehicles.Vector3.tuple (Runtime class dictionary)
- items.vehicles.Vector3 — DECLARES_PROPERTY → items.vehicles.Vector3.isReference (Runtime property descriptor)
- items.vehicles.Vector3 — DECLARES_PROPERTY → items.vehicles.Vector3.length (Runtime property descriptor)
- items.vehicles.Vector3 — DECLARES_PROPERTY → items.vehicles.Vector3.lengthSquared (Runtime property descriptor)
- items.vehicles.Vector3 — DECLARES_PROPERTY → items.vehicles.Vector3.pitch (Runtime property descriptor)
- items.vehicles.Vector3 — DECLARES_PROPERTY → items.vehicles.Vector3.x (Runtime property descriptor)
- items.vehicles.Vector3 — DECLARES_PROPERTY → items.vehicles.Vector3.y (Runtime property descriptor)
- items.vehicles.Vector3 — DECLARES_PROPERTY → items.vehicles.Vector3.yaw (Runtime property descriptor)
- items.vehicles.Vector3 — DECLARES_PROPERTY → items.vehicles.Vector3.z (Runtime property descriptor)
- items.vehicles.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.vehicles.VehicleComponents — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.getCost (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.getDevices (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.getShot (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.hasTag (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.installComponent (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.installModifications (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.installTurret (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.prerequisites (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_METHOD → items.vehicles.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.hasBurst (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.hasCharge (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.maxHealth (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.modifications (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.objectSlots (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.role (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — DECLARES_PROPERTY → items.vehicles.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- items.vehicles.VehicleDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.VehicleList — DECLARES_METHOD → items.vehicles.VehicleList._VehicleList__readVehicleList (Runtime class dictionary)
- items.vehicles.VehicleList — DECLARES_METHOD → items.vehicles.VehicleList.getCategories (Runtime class dictionary)
- items.vehicles.VehicleList — DECLARES_METHOD → items.vehicles.VehicleList.getIDsByName (Runtime class dictionary)
- items.vehicles.VehicleList — DECLARES_METHOD → items.vehicles.VehicleList.getIDsByVehName (Runtime class dictionary)
- items.vehicles.VehicleList — DECLARES_METHOD → items.vehicles.VehicleList.getLevelByTypeCompDescr (Runtime class dictionary)
- items.vehicles.VehicleList — DECLARES_METHOD → items.vehicles.VehicleList.getList (Runtime class dictionary)
- items.vehicles.VehicleList — DECLARES_METHOD → items.vehicles.VehicleList.getTypeCompDescrsByLevel (Runtime class dictionary)
- items.vehicles.VehicleList — DECLARES_METHOD → items.vehicles.VehicleList.isVehicleExisting (Runtime class dictionary)
- items.vehicles.VehicleList — DECLARES_METHOD → items.vehicles.VehicleList.isVehicleExistingByCD (Runtime class dictionary)
- items.vehicles.VehicleList — DECLARES_METHOD → items.vehicles.VehicleList.isVehicleExistingByType (Runtime class dictionary)
- items.vehicles.VehicleList — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.VehiclePartName — DECLARES_METHOD → items.vehicles.VehiclePartName.getIdx (Runtime class dictionary)
- items.vehicles.VehiclePartName — DECLARES_METHOD → items.vehicles.VehiclePartName.getName (Runtime class dictionary)
- items.vehicles.VehiclePartName — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.VehicleSelector — DECLARES_METHOD → items.vehicles.VehicleSelector.fromString (Runtime class dictionary)
- items.vehicles.VehicleSelector — DECLARES_METHOD → items.vehicles.VehicleSelector.match (Runtime class dictionary)
- items.vehicles.VehicleSelector — DECLARES_METHOD → items.vehicles.VehicleSelector.matches (Runtime class dictionary)
- items.vehicles.VehicleSelector — DECLARES_METHOD → items.vehicles.VehicleSelector.predicateAsSet (Runtime class dictionary)
- items.vehicles.VehicleSelector — DECLARES_PROPERTY → items.vehicles.VehicleSelector.ctags (Runtime property descriptor)
- items.vehicles.VehicleSelector — DECLARES_PROPERTY → items.vehicles.VehicleSelector.etags (Runtime property descriptor)
- items.vehicles.VehicleSelector — DECLARES_PROPERTY → items.vehicles.VehicleSelector.vtags (Runtime property descriptor)
- items.vehicles.VehicleSelector — INHERITS → items.vehicles.NoneVehicleSelector (Runtime class __bases__)
- items.vehicles.VehicleType — DECLARES_METHOD → items.vehicles.VehicleType._VehicleType____checkPartMatchingTags (Runtime class dictionary)
- items.vehicles.VehicleType — DECLARES_METHOD → items.vehicles.VehicleType._VehicleType__checkMatchingTags (Runtime class dictionary)
- items.vehicles.VehicleType — DECLARES_METHOD → items.vehicles.VehicleType._VehicleType__collectDefaultUnlocks (Runtime class dictionary)
- items.vehicles.VehicleType — DECLARES_METHOD → items.vehicles.VehicleType._VehicleType__convertAndValidateUnlocksDescrs (Runtime class dictionary)
- items.vehicles.VehicleType — DECLARES_METHOD → items.vehicles.VehicleType._VehicleType__getActionsFromRole (Runtime class dictionary)
- items.vehicles.VehicleType — DECLARES_METHOD → items.vehicles.VehicleType._VehicleType__getClassFromTags (Runtime class dictionary)
- items.vehicles.VehicleType — DECLARES_METHOD → items.vehicles.VehicleType._VehicleType__getRoleFromTags (Runtime class dictionary)
- items.vehicles.VehicleType — DECLARES_METHOD → items.vehicles.VehicleType.getGuns (Runtime class dictionary)
- items.vehicles.VehicleType — DECLARES_METHOD → items.vehicles.VehicleType.getVehicleClass (Runtime class dictionary)
- items.vehicles.VehicleType — DECLARES_METHOD → items.vehicles.VehicleType.retrieveSectionToSave (Runtime class dictionary)
- items.vehicles.VehicleType — DECLARES_METHOD → items.vehicles.VehicleType.saveCustomization (Runtime class dictionary)
- items.vehicles.VehicleType — DECLARES_METHOD → items.vehicles.VehicleType.update (Runtime class dictionary)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.description (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.innationID (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.isCustomizationLocked (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.isEliteByDefault (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.isEquipmentLocked (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.isOptionalDevicesLocked (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.isRestoredWithStyle (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.longDescriptionSpecial (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.progressionDecalsOnly (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.shortDescriptionSpecial (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.shortUserString (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.shouldStopEngineOnSiegeSwitch (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.siegeDeviceName (Runtime property descriptor)
- items.vehicles.VehicleType — DECLARES_PROPERTY → items.vehicles.VehicleType.userString (Runtime property descriptor)
- items.vehicles.VehicleType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.VehicleValue — DECLARES_METHOD → items.vehicles.VehicleValue._asdict (Runtime class dictionary)
- items.vehicles.VehicleValue — DECLARES_METHOD → items.vehicles.VehicleValue._make (Runtime class dictionary)
- items.vehicles.VehicleValue — DECLARES_METHOD → items.vehicles.VehicleValue._replace (Runtime class dictionary)
- items.vehicles.VehicleValue — DECLARES_PROPERTY → items.vehicles.VehicleValue.compact_descriptor (Runtime property descriptor)
- items.vehicles.VehicleValue — DECLARES_PROPERTY → items.vehicles.VehicleValue.ctx (Runtime property descriptor)
- items.vehicles.VehicleValue — DECLARES_PROPERTY → items.vehicles.VehicleValue.subsection (Runtime property descriptor)
- items.vehicles.VehicleValue — DECLARES_PROPERTY → items.vehicles.VehicleValue.vehicle_name (Runtime property descriptor)
- items.vehicles.VehicleValue — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.vehicles.WGPickleSerializer — DECLARES_METHOD → items.vehicles.WGPickleSerializer.deserialize (Runtime class dictionary)
- items.vehicles.WGPickleSerializer — DECLARES_METHOD → items.vehicles.WGPickleSerializer.rollbackSideEffects (Runtime class dictionary)
- items.vehicles.WGPickleSerializer — DECLARES_METHOD → items.vehicles.WGPickleSerializer.serialize (Runtime class dictionary)
- items.vehicles.WGPickleSerializer — INHERITS → persistent_data_cache_common.serializers.ISerializer (Runtime class __bases__)
- items.vehicles._CacheSerializer — DECLARES_METHOD → items.vehicles._CacheSerializer._validate (Runtime class dictionary)
- items.vehicles._CacheSerializer — DECLARES_METHOD → items.vehicles._CacheSerializer.deserialize (Runtime class dictionary)
- items.vehicles._CacheSerializer — DECLARES_METHOD → items.vehicles._CacheSerializer.rollbackSideEffects (Runtime class dictionary)
- items.vehicles._CacheSerializer — DECLARES_METHOD → items.vehicles._CacheSerializer.serialize (Runtime class dictionary)
- items.vehicles._CacheSerializer — INHERITS → persistent_data_cache_common.serializers.WGPickleSerializer (Runtime class __bases__)
- items.vehicles._ITEM_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.cached_property — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.vehicles.long — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicles — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- items.vehicles — EXPOSES_RUNTIME_INSTANCE → items.vehicles.VehicleList (Instance found in module global namespace)
- items.vehicles — IMPORTS → BigWorld (Runtime module namespace reference)
- items.vehicles — IMPORTS → CustomEffect (Runtime module namespace reference)
- items.vehicles — IMPORTS → ReloadEffect (Runtime module namespace reference)
- items.vehicles — IMPORTS → Vehicular (Runtime module namespace reference)
- items.vehicles — IMPORTS → copy (Runtime module namespace reference)
- items.vehicles — IMPORTS → helpers.EffectsList (Runtime module namespace reference)
- items.vehicles — IMPORTS → helpers.i18n (Runtime module namespace reference)
- items.vehicles — IMPORTS → items (Runtime module namespace reference)
- items.vehicles — IMPORTS → items._xml (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.common_extras (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.components.chassis_components (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.components.gun_components (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.components.shared_components (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.components.shell_components (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.components.skills_constants (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.readers.chassis_readers (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.readers.gun_readers (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.readers.prefab_effects_readers (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.readers.shared_readers (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.readers.sound_readers (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.vehicle_items (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.writers.chassis_writers (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.writers.gun_writers (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.writers.shared_writers (Runtime module namespace reference)
- items.vehicles — IMPORTS → items.writers.sound_writers (Runtime module namespace reference)
- items.vehicles — IMPORTS → itertools (Runtime module namespace reference)
- items.vehicles — IMPORTS → material_kinds (Runtime module namespace reference)
- items.vehicles — IMPORTS → nation_change (Runtime module namespace reference)
- items.vehicles — IMPORTS → nations (Runtime module namespace reference)
- items.vehicles — IMPORTS → os (Runtime module namespace reference)
- items.vehicles — IMPORTS → persistent_data_cache_common (Runtime module namespace reference)
- items.vehicles — IMPORTS → struct (Runtime module namespace reference)
- items.vehicles — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:45Z | runtime_introspection | Read-only REPL inventory: 792 symbols and 524 relationships.
