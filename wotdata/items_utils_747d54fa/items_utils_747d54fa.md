# items.utils runtime API

- Module: items.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:40Z
- Symbols: 179
- Resources: 0

## Runtime symbols

### items.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "AdditiveBattleBooster", 
    "AmmoIterator", 
    "Any", 
    "CLIENT_VEHICLE_ATTRIBUTE_FACTORS", 
    "CUSTOMIZATION_SLOTS_VEHICLE_PARTS", 
    "Dict", 
    "ExtraShotClipParams", 
    "IS_CLIENT", 
    "ITEM_TYPES", 
    "Iterable", 
    "LOG_ERROR", 
    "MAX_SKILL_LEVEL", 
    "MIN_ROLE_LEVEL", 
    "ResMgr", 
    "StaticOptionalDevice", 
    "Tuple", 
    "VEHICLE_TTC_ASPECTS", 
    "VehicleDescriptor", 
    "VehicleMechanicKey", 
    "_FORMAT_VEH_INFO_STRING_REXP", 
    "_VEH_INFO_STRING_CONVERTERS", 
    "_comparableFactors", 
    "_compareFactors", 
    "_generateTankman", 
    "_isFactor", 
    "_makeDefaultVehicleFactors", 
    "_replaceMissingTankmenWithDefaultOnes", 
    "_sumCrewLevelIncrease", 
    "_updateDualAccuracyCoolingDelay", 
    "absolute_import", 
    "basestring", 
    "commanderTutorXpBonusFactorForCrew", 
    "component_constants", 
    "copy", 
    "division", 
    "formatVehicleInfoString", 
    "generateDefaultCrew", 
    "getChassisRotationSpeed", 
    "getCircularVisionRadius", 
    "getClientInvisibility", 
    "getClipReloadTime", 
    "getClipTimeBetweenShots", 
    "getCrewAffectedFactors", 
    "getDefaultGlossTexture", 
    "getDifferVehiclePartNames", 
    "getDualGunReloadTime", 
    "getEditorOnlySection", 
    "getExtraReloadTime", 
    "getFirstReloadTime", 
    "getGunAimingTime", 
    "getGunRotationSpeed", 
    "getInvisibility", 
    "getItemDescrByCompactDescr", 
    "getRadioDistance", 
    "getReloadTime", 
    "getSkillsConfig", 
    "getTurretRotationSpeed", 
    "getTurretRotationSpeedFactor", 
    "getTwinGunReloadTime", 
    "getVehicleDescriptorWithoutMechanic", 
    "getVehicleDescriptorWithoutMechanics", 
    "getVehicleShotSpeedByFactors", 
    "isItemWithCompactDescrExist", 
    "isclose", 
    "lmap", 
    "long", 
    "makeDefaultClientVehicleAttributeFactors", 
    "partial", 
    "re", 
    "sub", 
    "tankmen", 
    "updateAttrFactorsWithSplit", 
    "updateVehicleAttrFactors", 
    "vehicleAttributeFactors", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### items.utils.AdditiveBattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_readLevelConfig", 
    "_updateVehicleAttrFactorsImpl"
  ], 
  "bases": [
    "items.artefacts.DynamicEquipment"
  ]
}

### items.utils.AdditiveBattleBooster._readLevelConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.AdditiveBattleBooster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.AdditiveBattleBooster._updateVehicleAttrFactorsImpl

- Kind: method
- Signature: (self, factors, levelParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.AdditiveBattleBooster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factors", 
      "levelParams"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.AmmoIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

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

### items.utils.AmmoIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.AmmoIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/account_shared.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.Dict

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

### items.utils.ExtraShotClipParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "extraReloadTime", 
    "getDefaultMechanicsMiscAttributes", 
    "isActiveMechanics", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.utils.ExtraShotClipParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.ExtraShotClipParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attr", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.ExtraShotClipParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.ExtraShotClipParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "section", 
      "readModifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.ExtraShotClipParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.ExtraShotClipParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.ExtraShotClipParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.ExtraShotClipParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.ExtraShotClipParams.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.ExtraShotClipParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescr", 
      "factors", 
      "aspect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.utils.ITEM_TYPES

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

### items.utils.Iterable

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
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

### items.utils.LOG_ERROR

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

### items.utils.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.utils.MIN_ROLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.utils.StaticOptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_factors", 
    "_readConfig", 
    "_readFactorsFromConfig", 
    "defineAttrsDict", 
    "factorsContainCrewLevelIncrease", 
    "getFactorValue", 
    "updateVehicleDescrAttrs"
  ], 
  "bases": [
    "items.artefacts.OptionalDevice"
  ]
}

### items.utils.StaticOptionalDevice._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.StaticOptionalDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.StaticOptionalDevice._readFactorsFromConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.StaticOptionalDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.StaticOptionalDevice.defineAttrsDict

- Kind: method
- Signature: (vehicleDescr, modulePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.StaticOptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "modulePath"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.StaticOptionalDevice.factorsContainCrewLevelIncrease

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.StaticOptionalDevice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.StaticOptionalDevice.getFactorValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.StaticOptionalDevice", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescr", 
      "attrPath", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.StaticOptionalDevice.updateVehicleDescrAttrs

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.StaticOptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.Tuple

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

### items.utils.VEHICLE_TTC_ASPECTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "RANGE", 
    "WHEN_MOVING", 
    "WHEN_SIEGE", 
    "WHEN_STILL"
  ], 
  "bases": []
}

### items.utils.VehicleDescriptor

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

### items.utils.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Kind: method
- Signature: (self, optDevicesLayouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__computeWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Kind: method
- Signature: (self, effectGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Kind: method
- Signature: (self, extData, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__installGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Kind: method
- Signature: (self, turrets, chassis)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Kind: method
- Signature: (self, hullDescr, callable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Kind: method
- Signature: (self, shotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Kind: method
- Signature: (self, gunShotPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Kind: method
- Signature: (self, turretPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._rebuildOptDevSlotsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor._updateSupplySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.activeGunShotIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.activeGunShotPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.activeTurretPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.applyDescrModifyAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.applyModificationsAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.applyOptDevFactorsForAspect

- Kind: method
- Signature: (self, factors, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.boundingRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.chassisCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.clipReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.computeBaseInvisibility

- Kind: method
- Signature: (self, crewFactor, camouflageId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.customRoleSlotTypeId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.defaultMaxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.getComponentsByType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.getCost

- Kind: method
- Signature: (self, itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.getDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.getHitTesterManagers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.getMaxRepairCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.getModificationsFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.getOptDevSupplySlot

- Kind: method
- Signature: (self, optDevCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.getPostProgressionDynAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.getPostProgressionModifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.getShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.gunReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.hasAutoSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.hasBurnout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.hasBurst

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.hasCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.hasDualAccuracy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.hasHydraulicChassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.hasRocketAcceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.hasSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.hasStagedJetBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.hasTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.hasTurboshaftEngine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.hasWheeledDash

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.installComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.installCustomRoleSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.installEnhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.installModifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.installOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.installOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.installTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.isAutoShootGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.isDualgunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.isHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.isPitchHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.isTwinGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.isUnlimitedClipVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.isWheeledOnMoveRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.isWheeledOnSpotRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.isWheeledVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.isYawHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.iterOptDevsWithSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.keepPrereqs

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.maxHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.mayInstallComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.mayInstallOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.mayInstallOptionalDevice

- Kind: method
- Signature: (self, compactDescr, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.mayInstallTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.maySwapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.minHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.modifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.objectSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.onSiegeStateChanged

- Kind: method
- Signature: (self, siegeMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.prerequisites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.rebuildAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.removeOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.rollingFriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.setCamouflage

- Kind: method
- Signature: (self, position, camouflageID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.setPlayerEmblem

- Kind: method
- Signature: (self, position, emblemID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.setPlayerInscription

- Kind: method
- Signature: (self, position, inscriptionID, startTime, durationDays, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleDescriptor.shootExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

### items.utils.VehicleDescriptor.swapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.utils.VehicleDescriptor", 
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

### items.utils.VehicleMechanicKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

### items.utils.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleMechanicKey"
}

### items.utils._comparableFactors

- Kind: function
- Signature: (original, changed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "original", 
      "changed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils._compareFactors

- Kind: function
- Signature: (original, changed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "original", 
      "changed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils._generateTankman

- Kind: function
- Signature: (vehicleDescr, roles, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicleDescr", 
      "roles", 
      "level"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils._isFactor

- Kind: function
- Signature: (a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "a"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils._makeDefaultVehicleFactors

- Kind: function
- Signature: (sample)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "sample"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils._replaceMissingTankmenWithDefaultOnes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicleDescr", 
      "crewCompactDescrs", 
      "level"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "100"
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils._sumCrewLevelIncrease

- Kind: function
- Signature: (eqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils._updateDualAccuracyCoolingDelay

- Kind: function
- Signature: (_, attr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "_", 
      "attr", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.utils.commanderTutorXpBonusFactorForCrew

- Kind: function
- Signature: (crew, ammo, vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "crew", 
      "ammo", 
      "vehCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.formatVehicleInfoString

- Kind: function
- Signature: (fmtStr, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fmtStr", 
      "descr"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.generateDefaultCrew

- Kind: function
- Signature: (vehicleType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "level"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getChassisRotationSpeed

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getCircularVisionRadius

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getClientInvisibility

- Kind: function
- Signature: (vehicleDescr, vehicle, camouflageFactor, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicleDescr", 
      "vehicle", 
      "camouflageFactor", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getClipReloadTime

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "factors"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getClipTimeBetweenShots

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getCrewAffectedFactors

- Kind: function
- Signature: (vehicleDescr, crewCompactDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "crewCompactDescrs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getDefaultGlossTexture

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
    "filename": "scripts/common/items/utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getDifferVehiclePartNames

- Kind: function
- Signature: (newVehDescr, oldVehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "newVehDescr", 
      "oldVehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getDualGunReloadTime

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "factors"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getEditorOnlySection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "createNewSection"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getExtraReloadTime

- Kind: function
- Signature: (vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getFirstReloadTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicleDescr", 
      "factors", 
      "ignoreRespawn", 
      "shellsAmount"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "0"
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getGunAimingTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicleDescr", 
      "factors", 
      "gunDescr", 
      "miscFactorName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getGunRotationSpeed

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getInvisibility

- Kind: function
- Signature: (vehicleDescr, factors, baseInvisibility, isMoving)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicleDescr", 
      "factors", 
      "baseInvisibility", 
      "isMoving"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getItemDescrByCompactDescr

- Kind: function
- Signature: (compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getRadioDistance

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getReloadTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicleDescr", 
      "factors", 
      "gunDescr", 
      "miscFactorName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getSkillsConfig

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
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getTurretRotationSpeed

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getTurretRotationSpeedFactor

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getTwinGunReloadTime

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getVehicleDescriptorWithoutMechanic

- Kind: function
- Signature: (vDescr, mechanicToDrop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vDescr", 
      "mechanicToDrop"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getVehicleDescriptorWithoutMechanics

- Kind: function
- Signature: (vDescr, mechanicsToDrop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vDescr", 
      "mechanicsToDrop"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.getVehicleShotSpeedByFactors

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

### items.utils.isItemWithCompactDescrExist

- Kind: function
- Signature: (compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.isclose

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "a", 
      "b", 
      "rel_tol", 
      "abs_tol"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1e-09", 
      "0.0"
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.lmap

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

### items.utils.long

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

### items.utils.makeDefaultClientVehicleAttributeFactors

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
    "filename": "scripts/common/items/utils.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.partial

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

### items.utils.sub

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sub(a, b) -- Same as a - b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "sub(a, b) -- Same as a - b.", 
    "kind": "native_callable"
  }
}

### items.utils.updateAttrFactorsWithSplit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "vehicleDescr", 
      "crewCompactDescrs", 
      "eqs", 
      "factors", 
      "additionalCrewLevelIncrease", 
      "isModifySkillProcessors"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.updateVehicleAttrFactors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "vehicleDescr", 
      "crewCompactDescrs", 
      "eqs", 
      "factors", 
      "aspect", 
      "additionalCrewLevelIncrease", 
      "isModifySkillProcessors"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.utils.vehicleAttributeFactors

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

### items.utils.viewitems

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

### items.utils.viewvalues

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.utils.AdditiveBattleBooster — DECLARES_METHOD → items.utils.AdditiveBattleBooster._readLevelConfig (Runtime class dictionary)
- items.utils.AdditiveBattleBooster — DECLARES_METHOD → items.utils.AdditiveBattleBooster._updateVehicleAttrFactorsImpl (Runtime class dictionary)
- items.utils.AdditiveBattleBooster — INHERITS → items.artefacts.DynamicEquipment (Runtime class __bases__)
- items.utils.AmmoIterator — DECLARES_METHOD → items.utils.AmmoIterator.next (Runtime class dictionary)
- items.utils.AmmoIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- items.utils.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.utils.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.utils.ExtraShotClipParams — DECLARES_METHOD → items.utils.ExtraShotClipParams._applyMechanicsAttrs (Runtime class dictionary)
- items.utils.ExtraShotClipParams — DECLARES_METHOD → items.utils.ExtraShotClipParams._readMechanicsParams (Runtime class dictionary)
- items.utils.ExtraShotClipParams — DECLARES_METHOD → items.utils.ExtraShotClipParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.utils.ExtraShotClipParams — DECLARES_METHOD → items.utils.ExtraShotClipParams.isActiveMechanics (Runtime class dictionary)
- items.utils.ExtraShotClipParams — DECLARES_METHOD → items.utils.ExtraShotClipParams.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.utils.ExtraShotClipParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.utils.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- items.utils.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- items.utils.StaticOptionalDevice — DECLARES_METHOD → items.utils.StaticOptionalDevice._readConfig (Runtime class dictionary)
- items.utils.StaticOptionalDevice — DECLARES_METHOD → items.utils.StaticOptionalDevice._readFactorsFromConfig (Runtime class dictionary)
- items.utils.StaticOptionalDevice — DECLARES_METHOD → items.utils.StaticOptionalDevice.defineAttrsDict (Runtime class dictionary)
- items.utils.StaticOptionalDevice — DECLARES_METHOD → items.utils.StaticOptionalDevice.factorsContainCrewLevelIncrease (Runtime class dictionary)
- items.utils.StaticOptionalDevice — DECLARES_METHOD → items.utils.StaticOptionalDevice.getFactorValue (Runtime class dictionary)
- items.utils.StaticOptionalDevice — DECLARES_METHOD → items.utils.StaticOptionalDevice.updateVehicleDescrAttrs (Runtime class dictionary)
- items.utils.StaticOptionalDevice — INHERITS → items.artefacts.OptionalDevice (Runtime class __bases__)
- items.utils.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.getCost (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.getDevices (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.getShot (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.hasTag (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.installComponent (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.installModifications (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.installTurret (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.prerequisites (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_METHOD → items.utils.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.hasBurst (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.hasCharge (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.maxHealth (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.modifications (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.objectSlots (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.role (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- items.utils.VehicleDescriptor — DECLARES_PROPERTY → items.utils.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- items.utils.VehicleDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.utils.VehicleMechanicKey — DECLARES_PROPERTY → items.utils.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- items.utils.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- items.utils.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- items.utils.long — INHERITS → __builtin__.object (Runtime class __bases__)
- items.utils.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- items.utils — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- items.utils — IMPORTS → ResMgr (Runtime module namespace reference)
- items.utils — IMPORTS → copy (Runtime module namespace reference)
- items.utils — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.utils — IMPORTS → items.tankmen (Runtime module namespace reference)
- items.utils — IMPORTS → items.vehicles (Runtime module namespace reference)
- items.utils — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:40Z | runtime_introspection | Read-only REPL inventory: 179 symbols and 135 relationships.
