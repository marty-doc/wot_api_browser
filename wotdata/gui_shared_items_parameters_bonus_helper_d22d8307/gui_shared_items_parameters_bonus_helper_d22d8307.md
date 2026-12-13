# gui.shared.items_parameters.bonus_helper runtime API

- Module: gui.shared.items_parameters.bonus_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:23Z
- Symbols: 200
- Resources: 0

## Runtime symbols

### gui.shared.items_parameters.bonus_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "ACTION_TYPES", 
    "BonusExtractor", 
    "BonusTypes", 
    "CONDITIONAL_BONUSES", 
    "CREW_MASTERY_BONUSES", 
    "EXTRAS_CAMOUFLAGE", 
    "EasyTankEquipBonusExtractor", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "KPI", 
    "PostProgressionBonusExtractor", 
    "SeasonType", 
    "TankSetupBonusExtractor", 
    "VEHICLE_ATTR_TO_KPI_NAME_MAP", 
    "VehicleParams", 
    "_BonusSorter", 
    "_CustomizedVehicleParams", 
    "_NOT_STACK_BONUSES", 
    "_PARTIALLY_SITUATIONAL_BONUSES", 
    "_SITUATIONAL_BONUSES", 
    "_VEHICLE_MODIFIERS", 
    "_VEHICLE_RESTRICTION_BONUSES", 
    "_loaderMagMasteryValidator", 
    "_loaderSecondChanceValidator", 
    "_removeBattleBoosterModifier", 
    "_removeCamouflageModifier", 
    "_removeEquipmentModifier", 
    "_removeOptionalDeviceModifier", 
    "_removePostProgressionBaseModifications", 
    "_removePostProgressionModification", 
    "_removeSkillModifier", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "findFirst", 
    "getParamExtendedData", 
    "isAppropriateVehicle", 
    "isAutoReloadGun", 
    "isAutoShootGun", 
    "isSituationalBonus", 
    "itervalues", 
    "typing", 
    "vehicles"
  ]
}

### gui.shared.items_parameters.bonus_helper.ACTION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

### gui.shared.items_parameters.bonus_helper.BonusExtractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BonusExtractor__extractParamValue", 
    "_BonusExtractor__removeNoEffectCrewBooster", 
    "_BonusExtractor__reorderDevices", 
    "_BonusExtractor__reorderSkills", 
    "_getCopyVehicle", 
    "_removeNonTargetSituationalBonuses", 
    "extractBonus", 
    "getBonusInfo", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__extractParamValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

### gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__removeNoEffectCrewBooster

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

### gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__reorderDevices

- Kind: method
- Signature: (devices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

### gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__reorderSkills

- Kind: method
- Signature: (bonuses, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

### gui.shared.items_parameters.bonus_helper.BonusExtractor._getCopyVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

### gui.shared.items_parameters.bonus_helper.BonusExtractor._removeNonTargetSituationalBonuses

- Kind: method
- Signature: (self, targetBonusID, bonusGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

### gui.shared.items_parameters.bonus_helper.BonusExtractor.extractBonus

- Kind: method
- Signature: (self, bonusGroup, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

### gui.shared.items_parameters.bonus_helper.BonusExtractor.getBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.BonusExtractor"
}

### gui.shared.items_parameters.bonus_helper.BonusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BASE_MODIFICATION", 
    "BATTLE_BOOSTER", 
    "EQUIPMENT", 
    "EXTRA", 
    "OPTIONAL_DEVICE", 
    "PAIR_MODIFICATION", 
    "PERK", 
    "POSSIBLE", 
    "ROLE", 
    "SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.bonus_helper.EXTRAS_CAMOUFLAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.bonus_helper.EasyTankEquipBonusExtractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCopyVehicle"
  ], 
  "bases": [
    "gui.shared.items_parameters.bonus_helper.BonusExtractor"
  ]
}

### gui.shared.items_parameters.bonus_helper.EasyTankEquipBonusExtractor._getCopyVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.EasyTankEquipBonusExtractor"
}

### gui.shared.items_parameters.bonus_helper.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.items_parameters.bonus_helper.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.items_parameters.bonus_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

### gui.shared.items_parameters.bonus_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

### gui.shared.items_parameters.bonus_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

### gui.shared.items_parameters.bonus_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

### gui.shared.items_parameters.bonus_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

### gui.shared.items_parameters.bonus_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

### gui.shared.items_parameters.bonus_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.IItemsCache"
}

### gui.shared.items_parameters.bonus_helper.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.bonus_helper.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

### gui.shared.items_parameters.bonus_helper.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

### gui.shared.items_parameters.bonus_helper.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

### gui.shared.items_parameters.bonus_helper.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

### gui.shared.items_parameters.bonus_helper.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

### gui.shared.items_parameters.bonus_helper.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

### gui.shared.items_parameters.bonus_helper.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

### gui.shared.items_parameters.bonus_helper.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

### gui.shared.items_parameters.bonus_helper.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

### gui.shared.items_parameters.bonus_helper.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.KPI"
}

### gui.shared.items_parameters.bonus_helper.PostProgressionBonusExtractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCopyVehicle"
  ], 
  "bases": [
    "gui.shared.items_parameters.bonus_helper.BonusExtractor"
  ]
}

### gui.shared.items_parameters.bonus_helper.PostProgressionBonusExtractor._getCopyVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.PostProgressionBonusExtractor"
}

### gui.shared.items_parameters.bonus_helper.SeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.bonus_helper.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.SeasonType"
}

### gui.shared.items_parameters.bonus_helper.TankSetupBonusExtractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCopyVehicle"
  ], 
  "bases": [
    "gui.shared.items_parameters.bonus_helper.BonusExtractor"
  ]
}

### gui.shared.items_parameters.bonus_helper.TankSetupBonusExtractor._getCopyVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.TankSetupBonusExtractor"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 139, 
  "attribute_names": [
    "_VehicleParams__adjustmentCoefficient", 
    "_VehicleParams__calcClipFireRate", 
    "_VehicleParams__calcClipFireRateSituational", 
    "_VehicleParams__calcParamWithSkillFactorAmp", 
    "_VehicleParams__calcRealChassisRepairTime", 
    "_VehicleParams__calcReloadTime", 
    "_VehicleParams__calculateCircularVisionRadius", 
    "_VehicleParams__calculateDamageOrPiercingRandom", 
    "_VehicleParams__currentShot", 
    "_VehicleParams__getChassisPhysics", 
    "_VehicleParams__getEnginePhysics", 
    "_VehicleParams__getEnginePower", 
    "_VehicleParams__getFactorValueFromSkill", 
    "_VehicleParams__getGunYawLimits", 
    "_VehicleParams__getInvisibilityValues", 
    "_VehicleParams__getKpiValueFromSkillConfig", 
    "_VehicleParams__getPitchLimitsValues", 
    "_VehicleParams__getRealSpeedLimit", 
    "_VehicleParams__getSwitchOffTime", 
    "_VehicleParams__getSwitchOnTime", 
    "_VehicleParams__getTerrainResistanceFactors", 
    "_VehicleParams__hasAutoReload", 
    "_VehicleParams__hasBurst", 
    "_VehicleParams__hasClipGun", 
    "_VehicleParams__hasDualGun", 
    "_VehicleParams__hasHydraulicSiegeMode", 
    "_VehicleParams__hasTurboshaftSwitchMode", 
    "_VehicleParams__hasTurret", 
    "_VehicleParams__hasTwinGun", 
    "_VehicleParams__hasUnlimitedClipGun", 
    "_VehicleParams__hasUnsupportedSwitchMode", 
    "_VehicleParams__hasVehicleMechanic", 
    "_VehicleParams__hasWheeledSwitchMode", 
    "_VehicleParams__mapGrounds", 
    "_VehicleParams__shotDispersionAngle", 
    "_VehicleParams__speedLimits", 
    "_getVehicleDescriptor", 
    "aimingTime", 
    "aimingTimeSituational", 
    "artNotificationDelayFactor", 
    "artNotificationDelayFactorSituational", 
    "autoReloadTime", 
    "autoReloadTimeSituational", 
    "autoShootClipFireRate", 
    "autoShootClipFireRateSituational", 
    "avgDamage", 
    "avgDamagePerMinute", 
    "avgDamagePerMinuteSituational", 
    "avgDamagePerSecond", 
    "avgPiercingPower", 
    "burstFireRate", 
    "chargeTime", 
    "chassisRepairTime", 
    "chassisRepairTimeSituational", 
    "chassisRotationSpeed", 
    "circularVisionRadius", 
    "circularVisionRadiusSituational", 
    "clipFireRate", 
    "clipFireRateSituational", 
    "continuousShotsPerMinute", 
    "damage", 
    "damagedModulesDetectionTime", 
    "damagedModulesDetectionTimeSituational", 
    "dualAccuracyAfterShotDispersionAngle", 
    "dualAccuracyCoolingDelay", 
    "enginePower", 
    "enginePowerPerTon", 
    "explosionRadius", 
    "fireExtinguishingRate", 
    "getAllDataDict", 
    "getBonuses", 
    "getParamsDict", 
    "getPenalties", 
    "gunYawLimits", 
    "hullArmor", 
    "invisibilityFactorAtShot", 
    "invisibilityMovingFactor", 
    "invisibilityStillFactor", 
    "maxHealth", 
    "maxMutableDamage", 
    "maxPiercingPower", 
    "maxSteeringLockAngle", 
    "mechanicsReloadDelay", 
    "minMutableDamage", 
    "minPiercingPower", 
    "piercingPower", 
    "pitchLimits", 
    "radioDistance", 
    "relativeArmor", 
    "relativeCamouflage", 
    "relativeMobility", 
    "relativePower", 
    "relativeVisibility", 
    "reloadTime", 
    "reloadTimeSecs", 
    "reloadTimeSecsSituational", 
    "reloadTimeSituational", 
    "rocketAccelerationEnginePower", 
    "rocketAccelerationReuseAndDuration", 
    "rocketAccelerationSpeedLimits", 
    "shellLoadingTime", 
    "shellLoadingTimeSituational", 
    "shotDispersionAngle", 
    "shotDispersionAngleSituational", 
    "softGroundFactor", 
    "speedLimits", 
    "stunMaxDuration", 
    "stunMinDuration", 
    "switchOffTime", 
    "switchOnTime", 
    "switchTime", 
    "temperatureAvgDamagePerMinute", 
    "temperatureReloadTime", 
    "turboshaftBurstFireRate", 
    "turboshaftEnginePower", 
    "turboshaftInvisibilityMovingFactor", 
    "turboshaftInvisibilityStillFactor", 
    "turboshaftSpeedModeSpeed", 
    "turboshaftSwitchOffTime", 
    "turboshaftSwitchOnTime", 
    "turboshaftSwitchTime", 
    "turretArmor", 
    "turretRotationSpeed", 
    "turretYawLimits", 
    "twinGunSwitchFireModeTime", 
    "twinGunTopSpeed", 
    "vehicleEnemySpottingTime", 
    "vehicleGunShotDispersionTurretRotation", 
    "vehicleWeight", 
    "wheelRiseSpeed", 
    "wheeledSpeedModeSpeed", 
    "wheeledSwitchOffTime", 
    "wheeledSwitchOnTime", 
    "wheeledSwitchTime", 
    "wheelsRotationSpeed"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.ParameterBase"
  ]
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__adjustmentCoefficient

- Kind: method
- Signature: (self, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcClipFireRate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcClipFireRateSituational

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcParamWithSkillFactorAmp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcRealChassisRepairTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calculateCircularVisionRadius

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calculateDamageOrPiercingRandom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__currentShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getChassisPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getEnginePhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getEnginePower

- Kind: method
- Signature: (self, power)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getFactorValueFromSkill

- Kind: method
- Signature: (self, skillName, argName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getGunYawLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getInvisibilityValues

- Kind: method
- Signature: (self, itemDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getKpiValueFromSkillConfig

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getPitchLimitsValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getRealSpeedLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getSwitchOffTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getSwitchOnTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getTerrainResistanceFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasAutoReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasClipGun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasDualGun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasHydraulicSiegeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasTurboshaftSwitchMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasTurret

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasTwinGun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasUnlimitedClipGun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasUnsupportedSwitchMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasVehicleMechanic

- Kind: method
- Signature: (self, vehicleMechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasWheeledSwitchMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__mapGrounds

- Kind: method
- Signature: (itemsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__shotDispersionAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__speedLimits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams._getVehicleDescriptor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.aimingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.aimingTimeSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.artNotificationDelayFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.artNotificationDelayFactorSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.autoReloadTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.autoReloadTimeSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.autoShootClipFireRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.autoShootClipFireRateSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamagePerMinute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamagePerMinuteSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamagePerSecond

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.avgPiercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.burstFireRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.chargeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.chassisRepairTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.chassisRepairTimeSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.chassisRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.circularVisionRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.circularVisionRadiusSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.clipFireRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.clipFireRateSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.continuousShotsPerMinute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.damage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.damagedModulesDetectionTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.damagedModulesDetectionTimeSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.dualAccuracyAfterShotDispersionAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.dualAccuracyCoolingDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.enginePower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.enginePowerPerTon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.explosionRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.fireExtinguishingRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.getAllDataDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.getParamsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.getPenalties

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.gunYawLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.hullArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.invisibilityFactorAtShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.invisibilityMovingFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.invisibilityStillFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.maxMutableDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.maxPiercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.maxSteeringLockAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.mechanicsReloadDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.minMutableDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.minPiercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.piercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.pitchLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.radioDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.relativeArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.relativeCamouflage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.relativeMobility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.relativePower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.relativeVisibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTimeSecs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTimeSecsSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTimeSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.rocketAccelerationEnginePower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.rocketAccelerationReuseAndDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.rocketAccelerationSpeedLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.shellLoadingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.shellLoadingTimeSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.shotDispersionAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.shotDispersionAngleSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.softGroundFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.speedLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.stunMaxDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.stunMinDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.switchOffTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.switchOnTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.switchTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.temperatureAvgDamagePerMinute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.temperatureReloadTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftBurstFireRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftEnginePower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftInvisibilityMovingFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftInvisibilityStillFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSpeedModeSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSwitchOffTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSwitchOnTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSwitchTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.turretArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.turretRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.turretYawLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.twinGunSwitchFireModeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.twinGunTopSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.vehicleEnemySpottingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.vehicleGunShotDispersionTurretRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.vehicleWeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.wheelRiseSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSpeedModeSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSwitchOffTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSwitchOnTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSwitchTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper.VehicleParams.wheelsRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.bonus_helper.VehicleParams"
}

### gui.shared.items_parameters.bonus_helper._BonusSorter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BonusSorter__conditionsSorter", 
    "_BonusSorter__getNumDependencies", 
    "_BonusSorter__notStackSorter", 
    "sort"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.bonus_helper._BonusSorter._BonusSorter__conditionsSorter

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper._BonusSorter"
}

### gui.shared.items_parameters.bonus_helper._BonusSorter._BonusSorter__getNumDependencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper._BonusSorter"
}

### gui.shared.items_parameters.bonus_helper._BonusSorter._BonusSorter__notStackSorter

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper._BonusSorter"
}

### gui.shared.items_parameters.bonus_helper._BonusSorter.sort

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper._BonusSorter"
}

### gui.shared.items_parameters.bonus_helper._CustomizedVehicleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleDescriptor"
  ], 
  "bases": [
    "gui.shared.items_parameters.params.VehicleParams"
  ]
}

### gui.shared.items_parameters.bonus_helper._CustomizedVehicleParams._getVehicleDescriptor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.bonus_helper._CustomizedVehicleParams"
}

### gui.shared.items_parameters.bonus_helper._loaderMagMasteryValidator

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper._loaderSecondChanceValidator

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper._removeBattleBoosterModifier

- Kind: function
- Signature: (vehicle, boosterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper._removeCamouflageModifier

- Kind: function
- Signature: (vehicle, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper._removeEquipmentModifier

- Kind: function
- Signature: (vehicle, eqName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper._removeOptionalDeviceModifier

- Kind: function
- Signature: (vehicle, optDevName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper._removePostProgressionBaseModifications

- Kind: function
- Signature: (vehicle, modificationsName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper._removePostProgressionModification

- Kind: function
- Signature: (vehicle, modificationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper._removeSkillModifier

- Kind: function
- Signature: (vehicle, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper.getParamExtendedData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper.isAppropriateVehicle

- Kind: function
- Signature: (bonusName, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper.isAutoReloadGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper.isAutoShootGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper.isSituationalBonus

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.bonus_helper.itervalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.shared.items_parameters.bonus_helper.BonusExtractor — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__extractParamValue (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__removeNoEffectCrewBooster (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__reorderDevices (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.BonusExtractor._BonusExtractor__reorderSkills (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.BonusExtractor._getCopyVehicle (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.BonusExtractor._removeNonTargetSituationalBonuses (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.BonusExtractor.extractBonus (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.BonusExtractor.getBonusInfo (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.BonusExtractor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.BonusTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.EasyTankEquipBonusExtractor — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.EasyTankEquipBonusExtractor._getCopyVehicle (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.EasyTankEquipBonusExtractor — INHERITS → gui.shared.items_parameters.bonus_helper.BonusExtractor (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.IItemsCache — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.IItemsCache.fini (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.IItemsCache — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.IItemsCache.init (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.IItemsCache — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.IItemsCache — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.IItemsCache.update (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.IItemsCache — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.IItemsCache — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.IItemsCache.items (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.IItemsCache — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.KPI — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.KPI — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.PostProgressionBonusExtractor — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.PostProgressionBonusExtractor._getCopyVehicle (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.PostProgressionBonusExtractor — INHERITS → gui.shared.items_parameters.bonus_helper.BonusExtractor (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.SeasonType — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.TankSetupBonusExtractor — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.TankSetupBonusExtractor._getCopyVehicle (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.TankSetupBonusExtractor — INHERITS → gui.shared.items_parameters.bonus_helper.BonusExtractor (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__adjustmentCoefficient (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcClipFireRate (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcClipFireRateSituational (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcParamWithSkillFactorAmp (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcRealChassisRepairTime (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calcReloadTime (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calculateCircularVisionRadius (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__calculateDamageOrPiercingRandom (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__currentShot (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getChassisPhysics (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getEnginePhysics (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getEnginePower (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getFactorValueFromSkill (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getGunYawLimits (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getInvisibilityValues (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getKpiValueFromSkillConfig (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getPitchLimitsValues (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getRealSpeedLimit (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getSwitchOffTime (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getSwitchOnTime (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__getTerrainResistanceFactors (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasAutoReload (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasBurst (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasClipGun (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasDualGun (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasHydraulicSiegeMode (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasTurboshaftSwitchMode (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasTurret (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasTwinGun (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasUnlimitedClipGun (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasUnsupportedSwitchMode (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasVehicleMechanic (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__hasWheeledSwitchMode (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__mapGrounds (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__shotDispersionAngle (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._VehicleParams__speedLimits (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams._getVehicleDescriptor (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams.getAllDataDict (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams.getBonuses (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper.VehicleParams.getPenalties (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.aimingTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.aimingTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.artNotificationDelayFactor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.artNotificationDelayFactorSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.autoReloadTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.autoReloadTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.autoShootClipFireRate (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.autoShootClipFireRateSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamage (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamagePerMinute (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamagePerMinuteSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.avgDamagePerSecond (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.avgPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.burstFireRate (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.chargeTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.chassisRepairTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.chassisRepairTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.chassisRotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.circularVisionRadius (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.circularVisionRadiusSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.clipFireRate (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.clipFireRateSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.continuousShotsPerMinute (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.damage (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.damagedModulesDetectionTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.damagedModulesDetectionTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.dualAccuracyAfterShotDispersionAngle (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.dualAccuracyCoolingDelay (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.enginePower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.enginePowerPerTon (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.explosionRadius (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.fireExtinguishingRate (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.gunYawLimits (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.hullArmor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.invisibilityFactorAtShot (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.invisibilityMovingFactor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.invisibilityStillFactor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.maxHealth (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.maxMutableDamage (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.maxPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.maxSteeringLockAngle (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.mechanicsReloadDelay (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.minMutableDamage (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.minPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.piercingPower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.pitchLimits (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.radioDistance (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.relativeArmor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.relativeCamouflage (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.relativeMobility (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.relativePower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.relativeVisibility (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTimeSecs (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTimeSecsSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.reloadTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.rocketAccelerationEnginePower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.rocketAccelerationReuseAndDuration (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.rocketAccelerationSpeedLimits (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.shellLoadingTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.shellLoadingTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.shotDispersionAngle (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.shotDispersionAngleSituational (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.softGroundFactor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.speedLimits (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.stunMaxDuration (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.stunMinDuration (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.switchOffTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.switchOnTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.switchTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.temperatureAvgDamagePerMinute (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.temperatureReloadTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftBurstFireRate (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftEnginePower (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftInvisibilityMovingFactor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftInvisibilityStillFactor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSpeedModeSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSwitchOffTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSwitchOnTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.turboshaftSwitchTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.turretArmor (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.turretRotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.turretYawLimits (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.twinGunSwitchFireModeTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.twinGunTopSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.vehicleEnemySpottingTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.vehicleGunShotDispersionTurretRotation (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.vehicleWeight (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.wheelRiseSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSpeedModeSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSwitchOffTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSwitchOnTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.wheeledSwitchTime (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.bonus_helper.VehicleParams.wheelsRotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.bonus_helper.VehicleParams — INHERITS → gui.shared.items_parameters.base_params.ParameterBase (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper._BonusSorter — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper._BonusSorter._BonusSorter__conditionsSorter (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper._BonusSorter — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper._BonusSorter._BonusSorter__getNumDependencies (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper._BonusSorter — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper._BonusSorter._BonusSorter__notStackSorter (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper._BonusSorter — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper._BonusSorter.sort (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper._BonusSorter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper._CustomizedVehicleParams — DECLARES_METHOD → gui.shared.items_parameters.bonus_helper._CustomizedVehicleParams._getVehicleDescriptor (Runtime class dictionary)
- gui.shared.items_parameters.bonus_helper._CustomizedVehicleParams — INHERITS → gui.shared.items_parameters.params.VehicleParams (Runtime class __bases__)
- gui.shared.items_parameters.bonus_helper — IMPORTS → copy (Runtime module namespace reference)
- gui.shared.items_parameters.bonus_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.items_parameters.bonus_helper — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.items_parameters.bonus_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:23Z | runtime_introspection | Read-only REPL inventory: 200 symbols and 185 relationships.
