# renewable_subscription_common.settings_helpers runtime API

- Module: renewable_subscription_common.settings_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:45Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### renewable_subscription_common.settings_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BattleParams", 
    "ONE_HOUR", 
    "SpecificModelProvider", 
    "SubscriptionSettingsStorage", 
    "WotPlusTier", 
    "_GlobalModelProvider", 
    "_ModelProvider", 
    "_logger", 
    "absolute_import", 
    "division", 
    "getCurrentModelTierSettings", 
    "getModelTierSettings", 
    "logging", 
    "renewableSubscriptionsConfigSchema", 
    "typing", 
    "vehicles"
  ]
}

### renewable_subscription_common.settings_helpers.BattleParams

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

### renewable_subscription_common.settings_helpers.ONE_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### renewable_subscription_common.settings_helpers.SpecificModelProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_modelRef", 
    "getModelRef"
  ], 
  "bases": [
    "renewable_subscription_common.settings_helpers._ModelProvider"
  ]
}

### renewable_subscription_common.settings_helpers.SpecificModelProvider.getModelRef

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SpecificModelProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "_getCurrentTierSettings", 
    "_getEnabledTierSettings", 
    "_getFeatureAvailability", 
    "_getSpecificTierSettings", 
    "_modelProvider", 
    "_tierID", 
    "getAdditionalXPBonusConfig", 
    "getAdditionalXPBonusCount", 
    "getAllProductCodes", 
    "getBadgesConfig", 
    "getBattleBonusesFeatureFactors", 
    "getBattlePassVehiclePointsListForMode", 
    "getBestBattlePassBonusTier", 
    "getCrewXPPerMinute", 
    "getDailyAttendanceQuestPrefix", 
    "getDefCrewXPPerMinute", 
    "getEnabledBadges", 
    "getExcludedMapsCount", 
    "getExclusiveVehicleConfig", 
    "getExclusiveVehicles", 
    "getExclusiveVehiclesCount", 
    "getGoldReserveGain", 
    "getMaxGoldReserveCapacity", 
    "getProBoostApplicableVehiclesLimit", 
    "getProBoostBonusFactors", 
    "getProBoostCompatibleVehicles", 
    "getProBoostCooldown", 
    "getProBoostExcludedTags", 
    "getProductCodesForTier", 
    "getTierAvailableFeatures", 
    "hasVehicleProBoostExcludedTags", 
    "isAdditionalXPBonusAvailable", 
    "isAdditionalXPBonusEnabled", 
    "isBadgesAvailable", 
    "isBadgesEnabled", 
    "isBattleBonusesAvailable", 
    "isBattleBonusesEnabled", 
    "isBattlePassBonusIncludedInAnyTier", 
    "isBattlePassFeatureAvailable", 
    "isBattlePassFeatureEnabled", 
    "isCrewAssistantAvailable", 
    "isCrewAssistantEnabled", 
    "isDailyAttendanceFeatureAvailable", 
    "isDailyAttendanceFeatureEnabled", 
    "isEnabledForSteam", 
    "isExcludedMapFeatureAvailable", 
    "isExcludedMapFeatureEnabled", 
    "isExclusiveVehicleAvailable", 
    "isExclusiveVehicleEnabled", 
    "isFreeDeluxeEquipmentDemountingAvailable", 
    "isFreeDeluxeEquipmentDemountingEnabled", 
    "isFreeEquipmentDemountingAvailable", 
    "isFreeEquipmentDemountingEnabled", 
    "isGoldReserveFeatureAvailable", 
    "isGoldReserveFeatureEnabled", 
    "isOptionalDevicesAssistantAvailable", 
    "isOptionalDevicesAssistantEnabled", 
    "isPassiveCrewXPAvailable", 
    "isPassiveCrewXPEnabled", 
    "isProBoostFeatureAvailable", 
    "isProBoostFeatureEnabled", 
    "isProductEnabledForSteam", 
    "isRenewableSubscriptionEnabled", 
    "isServiceRecordCustomizationAvailable", 
    "isServiceRecordCustomizationEnabled", 
    "isVehicleProBoostCompatible", 
    "iterTier", 
    "reverseIterTiers", 
    "updateTierID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getCurrentTierSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getEnabledTierSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getFeatureAvailability

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getSpecificTierSettings

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getAdditionalXPBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getAdditionalXPBonusCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getAllProductCodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBadgesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusType", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBestBattlePassBonusTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getCrewXPPerMinute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getDefCrewXPPerMinute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getEnabledBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExcludedMapsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExclusiveVehicleConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExclusiveVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getGoldReserveGain

- Kind: method
- Signature: (self, battleType, battleModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleType", 
      "battleModifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getMaxGoldReserveCapacity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostBonusFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostCompatibleVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostCooldown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatted"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostExcludedTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProductCodesForTier

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getTierAvailableFeatures

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBadgesAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBadgesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattleBonusesAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattleBonusesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattlePassFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattlePassFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isCrewAssistantAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isCrewAssistantEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isEnabledForSteam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExclusiveVehicleAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExclusiveVehicleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isPassiveCrewXPAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isPassiveCrewXPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isProBoostFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isProBoostFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isProductEnabledForSteam

- Kind: method
- Signature: (self, tier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isVehicleProBoostCompatible

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.iterTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.reverseIterTiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.updateTierID

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.WotPlusTier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### renewable_subscription_common.settings_helpers._GlobalModelProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getModelRef"
  ], 
  "bases": [
    "renewable_subscription_common.settings_helpers._ModelProvider"
  ]
}

### renewable_subscription_common.settings_helpers._GlobalModelProvider.getModelRef

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers._GlobalModelProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers._ModelProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getModelRef"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### renewable_subscription_common.settings_helpers._ModelProvider.getModelRef

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.settings_helpers._ModelProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers._logger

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

### renewable_subscription_common.settings_helpers.getCurrentModelTierSettings

- Kind: function
- Signature: (tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tierID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.getModelTierSettings

- Kind: function
- Signature: (model, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "tierID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.settings_helpers.renewableSubscriptionsConfigSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- renewable_subscription_common.settings_helpers.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- renewable_subscription_common.settings_helpers.SpecificModelProvider — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SpecificModelProvider.getModelRef (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SpecificModelProvider — INHERITS → renewable_subscription_common.settings_helpers._ModelProvider (Runtime class __bases__)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getCurrentTierSettings (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getEnabledTierSettings (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getFeatureAvailability (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage._getSpecificTierSettings (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getAdditionalXPBonusConfig (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getAdditionalXPBonusCount (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getAllProductCodes (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBadgesConfig (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getBestBattlePassBonusTier (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getCrewXPPerMinute (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getDefCrewXPPerMinute (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getEnabledBadges (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExcludedMapsCount (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExclusiveVehicleConfig (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExclusiveVehicles (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getExclusiveVehiclesCount (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getGoldReserveGain (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getMaxGoldReserveCapacity (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostBonusFactors (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostCompatibleVehicles (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostCooldown (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProBoostExcludedTags (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getProductCodesForTier (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.getTierAvailableFeatures (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBadgesAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBadgesEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattleBonusesAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattleBonusesEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattlePassFeatureAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isBattlePassFeatureEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isCrewAssistantAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isCrewAssistantEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isEnabledForSteam (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExclusiveVehicleAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isExclusiveVehicleEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isPassiveCrewXPAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isPassiveCrewXPEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isProBoostFeatureAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isProBoostFeatureEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isProductEnabledForSteam (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.isVehicleProBoostCompatible (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.iterTier (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.reverseIterTiers (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — DECLARES_METHOD → renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage.updateTierID (Runtime class dictionary)
- renewable_subscription_common.settings_helpers.SubscriptionSettingsStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.settings_helpers.WotPlusTier — INHERITS → __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.settings_helpers._GlobalModelProvider — DECLARES_METHOD → renewable_subscription_common.settings_helpers._GlobalModelProvider.getModelRef (Runtime class dictionary)
- renewable_subscription_common.settings_helpers._GlobalModelProvider — INHERITS → renewable_subscription_common.settings_helpers._ModelProvider (Runtime class __bases__)
- renewable_subscription_common.settings_helpers._ModelProvider — DECLARES_METHOD → renewable_subscription_common.settings_helpers._ModelProvider.getModelRef (Runtime class dictionary)
- renewable_subscription_common.settings_helpers._ModelProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.settings_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- renewable_subscription_common.settings_helpers — EXPOSES_RUNTIME_INSTANCE → renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- renewable_subscription_common.settings_helpers — IMPORTS → items.vehicles (Runtime module namespace reference)
- renewable_subscription_common.settings_helpers — IMPORTS → logging (Runtime module namespace reference)
- renewable_subscription_common.settings_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:45Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 81 relationships.
