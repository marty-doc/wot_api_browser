# renewable_subscription_common.schema runtime API

- Module: renewable_subscription_common.schema
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:44Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### renewable_subscription_common.schema

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_NAMES", 
    "Features", 
    "GameParamsSchema", 
    "GameParamsScopeFlags", 
    "IS_CLIENT", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "VEHICLE_CLASSES", 
    "_AdditionalXPBonusFeatureModel", 
    "_BPpoints", 
    "_BPpointsOverride", 
    "_BadgesFeatureModel", 
    "_BattleBonusesFeatureModel", 
    "_BattlePassFeature", 
    "_BonusFactors", 
    "_CompatibleVehicles", 
    "_CrewAssistantFeature", 
    "_CustomCompensation", 
    "_Customization", 
    "_DailyAttendanceFeatureModel", 
    "_ExcludedMapFeatureModel", 
    "_ExclusiveVehicle", 
    "_ExclusiveVehicleFeatureModel", 
    "_FeatureModel", 
    "_FreeEquipmentDemountingFeatureModel", 
    "_GoldReserveFeatureModel", 
    "_OptionalDevicesAssistantFeature", 
    "_PassiveCrewXPFeatureModel", 
    "_ProBoostFeatureModel", 
    "_ReserveGainsPerBattle", 
    "_ServiceRecordCustomizationFeature", 
    "_SubscriptionFeaturesModel", 
    "_SubscriptionFeaturesModelType", 
    "_SubscriptionFeaturesSchema", 
    "_SubscriptionFullModel", 
    "_TierFeatureModel", 
    "_TierModel", 
    "_additionalXPBonusFeatureSchema", 
    "_badgesFeatureSchema", 
    "_battleBonusesFeatureSchema", 
    "_battlePassFeatureSchema", 
    "_bonusFactorsSchema", 
    "_bpPointsOverrideSchema", 
    "_bpPointsSchema", 
    "_checkUniqListItems", 
    "_compatibleVehiclesSchema", 
    "_createBPpointsListField", 
    "_crewAssistantFeatureSchema", 
    "_customCompensationSchema", 
    "_customizationSchema", 
    "_dailyAttendanceFeatureSchema", 
    "_excludedMapFeatureSchema", 
    "_exclusiveVehicleFeatureSchema", 
    "_exclusiveVehicleSchema", 
    "_freeEquipmentDemountingFeatureSchema", 
    "_goldReserveFeatureSchema", 
    "_logger", 
    "_optionalDevicesAssistantFeatureSchema", 
    "_passiveCrewXPFeatureSchema", 
    "_proBoostFeatureSchema", 
    "_reserveGainsPerBattleTypeSchema", 
    "_serviceRecordCustomizationFeatureSchema", 
    "_subscriptionFeaturesSchema", 
    "_tierFeatureSchema", 
    "_tierSchema", 
    "_validateStyle", 
    "_validateVehicle", 
    "absolute_import", 
    "clientFilter", 
    "constants", 
    "d2m_fields", 
    "exceptions", 
    "getAllIntergatedGameModes", 
    "iteritems", 
    "logging", 
    "models", 
    "renewableSubscriptionsConfigSchema", 
    "schemas", 
    "typing", 
    "validate", 
    "validateCustomizationItem", 
    "vehicles"
  ]
}

### renewable_subscription_common.schema.Features

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ADDITIONAL_XP", 
    "ALL", 
    "BADGES", 
    "BATTLE_BONUSES", 
    "BATTLE_PASS", 
    "CREW_ASSISTANT", 
    "DAILY_ATTENDANCE", 
    "EXCLUDED_MAP", 
    "EXCLUSIVE_VEHICLE", 
    "FREE_EQUIPMENT_DEMOUNTING", 
    "GOLD_RESERVE", 
    "OPTIONAL_DEVICES_ASSISTANT", 
    "PASSIVE_CREW_XP", 
    "PRO_BOOST", 
    "SERVICE_RECORD_CUSTOMIZATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### renewable_subscription_common.schema.GameParamsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### renewable_subscription_common.schema.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema.GameParamsSchema", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/schema.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### renewable_subscription_common.schema.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.schema.GameParamsSchema"
}

### renewable_subscription_common.schema.GameParamsScopeFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BASE", 
    "CELL_ARENA", 
    "CLIENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### renewable_subscription_common.schema.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### renewable_subscription_common.schema.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### renewable_subscription_common.schema.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### renewable_subscription_common.schema._AdditionalXPBonusFeatureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "applyCount", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._AdditionalXPBonusFeatureModel.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._AdditionalXPBonusFeatureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._BPpoints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_vehicleIntCDtoPoints", 
    "arenaBonusType", 
    "getPointsForVehicle", 
    "loss", 
    "overrides", 
    "win"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._BPpoints.getPointsForVehicle

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._BPpoints", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._BPpointsOverride

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "loss", 
    "vehicle", 
    "win"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._BadgesFeatureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "badgeIDs", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._BadgesFeatureModel.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._BadgesFeatureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._BattleBonusesFeatureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "bonusFactors", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._BattleBonusesFeatureModel.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._BattleBonusesFeatureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._BattlePassFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_bonusTypeToPoints", 
    "_getArenaBonusTypeIdByName", 
    "checkBPIntegratedModes", 
    "checkUniqArenaBonusTypes", 
    "getFeatureID", 
    "getVehiclePointListsForMode", 
    "points"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._BattlePassFeature._getArenaBonusTypeIdByName

- Kind: method
- Signature: (cls, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._BattlePassFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._BattlePassFeature.checkBPIntegratedModes

- Kind: method
- Signature: (cls, modelsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._BattlePassFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "modelsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._BattlePassFeature.checkUniqArenaBonusTypes

- Kind: method
- Signature: (cls, modelsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._BattlePassFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "modelsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._BattlePassFeature.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._BattlePassFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._BattlePassFeature.getVehiclePointListsForMode

- Kind: method
- Signature: (self, bonusType, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._BattlePassFeature", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusType", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._BonusFactors

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "creditsFactor", 
    "crewXPFactor", 
    "freeXPFactor", 
    "xpFactor"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._CompatibleVehicles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "excludedLevels", 
    "tankClass"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._CrewAssistantFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._CrewAssistantFeature.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._CrewAssistantFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._CustomCompensation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "credits", 
    "gold"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._Customization

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "customCompensation", 
    "styleId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._DailyAttendanceFeatureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFeatureID", 
    "questPrefix"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._DailyAttendanceFeatureModel.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._DailyAttendanceFeatureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._ExcludedMapFeatureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "count", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._ExcludedMapFeatureModel.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._ExcludedMapFeatureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._ExclusiveVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_vehicleIntCD", 
    "customization", 
    "getVehicleIntCD", 
    "noCrew", 
    "vehicleName"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._ExclusiveVehicle.getVehicleIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._ExclusiveVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._ExclusiveVehicleFeatureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "enabled", 
    "exclusiveVehicles", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._ExclusiveVehicleFeatureModel.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._ExclusiveVehicleFeatureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._FeatureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_available", 
    "available", 
    "enabled", 
    "getFeatureID", 
    "setAvailable"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._FeatureModel.available

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.schema._FeatureModel"
}

### renewable_subscription_common.schema._FeatureModel.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._FeatureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._FeatureModel.setAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._FeatureModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._FreeEquipmentDemountingFeatureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "deluxeEnabled", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._FreeEquipmentDemountingFeatureModel.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._FreeEquipmentDemountingFeatureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._GoldReserveFeatureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "checkUniqArenaBonusTypes", 
    "getArenaTypeToGain", 
    "getFeatureID", 
    "maxCapacity", 
    "reserveGainsPerBattleType"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._GoldReserveFeatureModel.checkUniqArenaBonusTypes

- Kind: method
- Signature: (cls, modelsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._GoldReserveFeatureModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "modelsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._GoldReserveFeatureModel.getArenaTypeToGain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._GoldReserveFeatureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._GoldReserveFeatureModel.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._GoldReserveFeatureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._OptionalDevicesAssistantFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._OptionalDevicesAssistantFeature.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._OptionalDevicesAssistantFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._PassiveCrewXPFeatureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFeatureID", 
    "xpPerMinute"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._PassiveCrewXPFeatureModel.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._PassiveCrewXPFeatureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._ProBoostFeatureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "applicableVehiclesLimit", 
    "bonusFactors", 
    "checkUniqueTankClasses", 
    "compatibleVehicles", 
    "cooldown", 
    "excludedTags", 
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._ProBoostFeatureModel.checkUniqueTankClasses

- Kind: method
- Signature: (cls, modelsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._ProBoostFeatureModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "modelsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._ProBoostFeatureModel.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._ProBoostFeatureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._ReserveGainsPerBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "arenaBonusType", 
    "draw", 
    "loss", 
    "minLevel", 
    "minTop", 
    "topType", 
    "win"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._ServiceRecordCustomizationFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFeatureID"
  ], 
  "bases": [
    "renewable_subscription_common.schema._FeatureModel"
  ]
}

### renewable_subscription_common.schema._ServiceRecordCustomizationFeature.getFeatureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._ServiceRecordCustomizationFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._SubscriptionFeaturesModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_availableFeatures", 
    "additionalXPBonusFeature", 
    "badgesFeature", 
    "battleBonusesFeature", 
    "battlePassFeature", 
    "crewAssistantFeature", 
    "dailyAttendanceFeature", 
    "excludedMapFeature", 
    "exclusiveVehicleFeature", 
    "freeEquipmentDemountingFeature", 
    "getAvailableFeatures", 
    "goldReserveFeature", 
    "optionalDevicesAssistantFeature", 
    "passiveCrewXPFeature", 
    "proBoostFeature", 
    "serviceRecordCustomizationFeature"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._SubscriptionFeaturesModel.getAvailableFeatures

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._SubscriptionFeaturesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._SubscriptionFeaturesSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "game_params_common.schema.GameParamsSchema"
  ]
}

### renewable_subscription_common.schema._SubscriptionFullModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initOverriddenTiers", 
    "_initTierSubscriptionCodes", 
    "_overriddenTiers", 
    "_tierProductCodes", 
    "enabled", 
    "enabledForSteam", 
    "getAllProductCodes", 
    "getTierProductCodes", 
    "getTierSettingsById", 
    "tiers"
  ], 
  "bases": [
    "renewable_subscription_common.schema._SubscriptionFeaturesModel"
  ]
}

### renewable_subscription_common.schema._SubscriptionFullModel._initOverriddenTiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._SubscriptionFullModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._SubscriptionFullModel._initTierSubscriptionCodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._SubscriptionFullModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._SubscriptionFullModel.getAllProductCodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._SubscriptionFullModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._SubscriptionFullModel.getTierProductCodes

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._SubscriptionFullModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._SubscriptionFullModel.getTierSettingsById

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._SubscriptionFullModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._TierFeatureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ForbiddenOverride", 
    "name", 
    "overriddenParams", 
    "validateOverrideFields"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._TierFeatureModel.validateOverrideFields

- Kind: method
- Signature: (cls, oParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._TierFeatureModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "oParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._TierModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "checkUniqFeatures", 
    "features", 
    "id", 
    "productCodes", 
    "productEnabledForSteam"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### renewable_subscription_common.schema._TierModel.checkUniqFeatures

- Kind: method
- Signature: (cls, modelsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.schema._TierModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "modelsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._checkUniqListItems

- Kind: function
- Signature: (modelsList, fieldGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "modelsList", 
      "fieldGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._createBPpointsListField

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._logger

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

### renewable_subscription_common.schema._subscriptionFeaturesSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

### renewable_subscription_common.schema._validateStyle

- Kind: function
- Signature: (styleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "styleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema._validateVehicle

- Kind: function
- Signature: (strDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "strDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/schema.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema.clientFilter

- Kind: function
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/scope.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema.getAllIntergatedGameModes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.schema.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### renewable_subscription_common.schema.renewableSubscriptionsConfigSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

### renewable_subscription_common.schema.validateCustomizationItem

- Kind: function
- Signature: (custData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "custData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/account_shared.py", 
    "first_line": 174, 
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

- renewable_subscription_common.schema.Features — INHERITS → __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.schema.GameParamsSchema — DECLARES_METHOD → renewable_subscription_common.schema.GameParamsSchema.getModel (Runtime class dictionary)
- renewable_subscription_common.schema.GameParamsSchema — DECLARES_PROPERTY → renewable_subscription_common.schema.GameParamsSchema.gpKey (Runtime property descriptor)
- renewable_subscription_common.schema.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- renewable_subscription_common.schema.GameParamsScopeFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- renewable_subscription_common.schema._AdditionalXPBonusFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._AdditionalXPBonusFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._AdditionalXPBonusFeatureModel — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._BPpointsOverride — INHERITS → dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._BPpoints — DECLARES_METHOD → renewable_subscription_common.schema._BPpoints.getPointsForVehicle (Runtime class dictionary)
- renewable_subscription_common.schema._BPpoints — INHERITS → dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._BadgesFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._BadgesFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._BadgesFeatureModel — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._BattleBonusesFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._BattleBonusesFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._BattleBonusesFeatureModel — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._BattlePassFeature — DECLARES_METHOD → renewable_subscription_common.schema._BattlePassFeature._getArenaBonusTypeIdByName (Runtime class dictionary)
- renewable_subscription_common.schema._BattlePassFeature — DECLARES_METHOD → renewable_subscription_common.schema._BattlePassFeature.checkBPIntegratedModes (Runtime class dictionary)
- renewable_subscription_common.schema._BattlePassFeature — DECLARES_METHOD → renewable_subscription_common.schema._BattlePassFeature.checkUniqArenaBonusTypes (Runtime class dictionary)
- renewable_subscription_common.schema._BattlePassFeature — DECLARES_METHOD → renewable_subscription_common.schema._BattlePassFeature.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._BattlePassFeature — DECLARES_METHOD → renewable_subscription_common.schema._BattlePassFeature.getVehiclePointListsForMode (Runtime class dictionary)
- renewable_subscription_common.schema._BattlePassFeature — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._BonusFactors — INHERITS → dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._CompatibleVehicles — INHERITS → dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._CrewAssistantFeature — DECLARES_METHOD → renewable_subscription_common.schema._CrewAssistantFeature.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._CrewAssistantFeature — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._CustomCompensation — INHERITS → dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._Customization — INHERITS → dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._DailyAttendanceFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._DailyAttendanceFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._DailyAttendanceFeatureModel — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._ExcludedMapFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._ExcludedMapFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._ExcludedMapFeatureModel — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._ExclusiveVehicleFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._ExclusiveVehicleFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._ExclusiveVehicleFeatureModel — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._ExclusiveVehicle — DECLARES_METHOD → renewable_subscription_common.schema._ExclusiveVehicle.getVehicleIntCD (Runtime class dictionary)
- renewable_subscription_common.schema._ExclusiveVehicle — INHERITS → dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._FeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._FeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._FeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._FeatureModel.setAvailable (Runtime class dictionary)
- renewable_subscription_common.schema._FeatureModel — DECLARES_PROPERTY → renewable_subscription_common.schema._FeatureModel.available (Runtime property descriptor)
- renewable_subscription_common.schema._FeatureModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._FreeEquipmentDemountingFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._FreeEquipmentDemountingFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._FreeEquipmentDemountingFeatureModel — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._GoldReserveFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._GoldReserveFeatureModel.checkUniqArenaBonusTypes (Runtime class dictionary)
- renewable_subscription_common.schema._GoldReserveFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._GoldReserveFeatureModel.getArenaTypeToGain (Runtime class dictionary)
- renewable_subscription_common.schema._GoldReserveFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._GoldReserveFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._GoldReserveFeatureModel — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._OptionalDevicesAssistantFeature — DECLARES_METHOD → renewable_subscription_common.schema._OptionalDevicesAssistantFeature.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._OptionalDevicesAssistantFeature — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._PassiveCrewXPFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._PassiveCrewXPFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._PassiveCrewXPFeatureModel — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._ProBoostFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._ProBoostFeatureModel.checkUniqueTankClasses (Runtime class dictionary)
- renewable_subscription_common.schema._ProBoostFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._ProBoostFeatureModel.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._ProBoostFeatureModel — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._ReserveGainsPerBattle — INHERITS → dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._ServiceRecordCustomizationFeature — DECLARES_METHOD → renewable_subscription_common.schema._ServiceRecordCustomizationFeature.getFeatureID (Runtime class dictionary)
- renewable_subscription_common.schema._ServiceRecordCustomizationFeature — INHERITS → renewable_subscription_common.schema._FeatureModel (Runtime class __bases__)
- renewable_subscription_common.schema._SubscriptionFeaturesModel — DECLARES_METHOD → renewable_subscription_common.schema._SubscriptionFeaturesModel.getAvailableFeatures (Runtime class dictionary)
- renewable_subscription_common.schema._SubscriptionFeaturesModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._SubscriptionFeaturesSchema — INHERITS → game_params_common.schema.GameParamsSchema (Runtime class __bases__)
- renewable_subscription_common.schema._SubscriptionFullModel — DECLARES_METHOD → renewable_subscription_common.schema._SubscriptionFullModel._initOverriddenTiers (Runtime class dictionary)
- renewable_subscription_common.schema._SubscriptionFullModel — DECLARES_METHOD → renewable_subscription_common.schema._SubscriptionFullModel._initTierSubscriptionCodes (Runtime class dictionary)
- renewable_subscription_common.schema._SubscriptionFullModel — DECLARES_METHOD → renewable_subscription_common.schema._SubscriptionFullModel.getAllProductCodes (Runtime class dictionary)
- renewable_subscription_common.schema._SubscriptionFullModel — DECLARES_METHOD → renewable_subscription_common.schema._SubscriptionFullModel.getTierProductCodes (Runtime class dictionary)
- renewable_subscription_common.schema._SubscriptionFullModel — DECLARES_METHOD → renewable_subscription_common.schema._SubscriptionFullModel.getTierSettingsById (Runtime class dictionary)
- renewable_subscription_common.schema._SubscriptionFullModel — INHERITS → renewable_subscription_common.schema._SubscriptionFeaturesModel (Runtime class __bases__)
- renewable_subscription_common.schema._TierFeatureModel — DECLARES_METHOD → renewable_subscription_common.schema._TierFeatureModel.validateOverrideFields (Runtime class dictionary)
- renewable_subscription_common.schema._TierFeatureModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema._TierModel — DECLARES_METHOD → renewable_subscription_common.schema._TierModel.checkUniqFeatures (Runtime class dictionary)
- renewable_subscription_common.schema._TierModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- renewable_subscription_common.schema — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- renewable_subscription_common.schema — EXPOSES_RUNTIME_INSTANCE → renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- renewable_subscription_common.schema — IMPORTS → constants (Runtime module namespace reference)
- renewable_subscription_common.schema — IMPORTS → dict2model.exceptions (Runtime module namespace reference)
- renewable_subscription_common.schema — IMPORTS → dict2model.fields (Runtime module namespace reference)
- renewable_subscription_common.schema — IMPORTS → dict2model.models (Runtime module namespace reference)
- renewable_subscription_common.schema — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- renewable_subscription_common.schema — IMPORTS → dict2model.validate (Runtime module namespace reference)
- renewable_subscription_common.schema — IMPORTS → items.vehicles (Runtime module namespace reference)
- renewable_subscription_common.schema — IMPORTS → logging (Runtime module namespace reference)
- renewable_subscription_common.schema — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:44Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 79 relationships.
