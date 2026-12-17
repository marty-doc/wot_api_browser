# items.components.shared_components runtime API

- Module: items.components.shared_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:09Z
- Symbols: 352
- Resources: 0

## Runtime symbols

### items.components.shared_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 105, 
  "attribute_names": [
    "ALLOWED_STATIC_ATTRS", 
    "AccuracyStacksParams", 
    "AttachmentSize", 
    "AttachmentSlotDescription", 
    "AutoreloaderSurgeParams", 
    "AuxiliaryRocketLauncherParams", 
    "BattleFuryParams", 
    "BustleFeedParams", 
    "Camouflage", 
    "ChargeShotParams", 
    "ChargeableBurstParams", 
    "ConcentrationModeParams", 
    "CrestMovingParams", 
    "CustomizationSlotDescription", 
    "DEBUFFS_TYPES", 
    "DEFAULT_CAMOUFLAGE", 
    "DEFAULT_DEVICE_HEALTH", 
    "DEFAULT_MATERIAL_INFO", 
    "DebuffsParams", 
    "DeviceHealth", 
    "EMPTY_CAMOUFLAGE", 
    "EmblemSlot", 
    "ExtraShotClipParams", 
    "GunMechanicsParams", 
    "HEATING_ZONES_GUN_STATE", 
    "HeatingZonesGunParams", 
    "I18nComponent", 
    "I18nExposedComponent", 
    "I18nString", 
    "IS_BOT", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "IS_WEB", 
    "ITEM_TYPES", 
    "ImprovedRammingParams", 
    "ImpulseData", 
    "KMH_TO_MS", 
    "LOG_WARNING", 
    "LodSettings", 
    "LowChargeShotParams", 
    "MECHANIC_NAME_TO_IDX", 
    "MaterialInfo", 
    "MechanicsParams", 
    "MiscSlot", 
    "ModelStatesPaths", 
    "NodesAndGroups", 
    "ObjectSlot", 
    "OverheatGunParams", 
    "OverheatStacksParams", 
    "PillboxSiegeModeParams", 
    "PowerModeParams", 
    "ProjectionDecalSlotDescription", 
    "PropellantGunDamageFactors", 
    "PropellantGunParams", 
    "PropellantGunStage", 
    "RechargeableNitroParams", 
    "ReflectionMetaclass", 
    "RocketAccelerationParams", 
    "SIGHT_POINTER_COMMON_CONSTANTS", 
    "SecondaryGunParams", 
    "ShellCalibrationBonus", 
    "ShellCalibrationParams", 
    "ShellSwitcherParams", 
    "SightPointerAbilityStage", 
    "SightPointerParams", 
    "SoftException", 
    "SpecBoostModeParams", 
    "SpeedTriggerData", 
    "StagedJetBoostersParams", 
    "StanceDanceParams", 
    "StationaryReloadParams", 
    "SupportWeaponParams", 
    "SwingingSettings", 
    "TargetDesignatorParams", 
    "TemperatureGunParams", 
    "TemperatureGunThermalState", 
    "TemperatureGunThermalStates", 
    "TickedImpulseData", 
    "VehicleMechanic", 
    "WheeledDashParams", 
    "_I18nConvertedFlags", 
    "_xml", 
    "absolute_import", 
    "addMechanicsParamsAttrs", 
    "c11n_constants", 
    "component_constants", 
    "division", 
    "i18n", 
    "isclose", 
    "lmap", 
    "lzip", 
    "namedtuple", 
    "partial", 
    "path_builder", 
    "pickle", 
    "radians", 
    "readImpulseData", 
    "readMechanicVariant", 
    "readShellCDsByName", 
    "readTickedImpulseData", 
    "reflectedNamedTuple", 
    "typing", 
    "viewitems", 
    "with_metaclass", 
    "xrange"
  ]
}

### items.components.shared_components.AccuracyStacksParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "aimBonusCap", 
    "aimLevelBonus", 
    "gainMaxSpd", 
    "gainTime", 
    "getDefaultMechanicsMiscAttributes", 
    "levelAfterShot", 
    "levelInitial", 
    "levelMax", 
    "stabilizeBonus"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.AccuracyStacksParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.AccuracyStacksParams", 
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
    "first_line": 1409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.AccuracyStacksParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.AccuracyStacksParams", 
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
    "first_line": 1386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.AccuracyStacksParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.AccuracyStacksParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.AttachmentSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "LARGE", 
    "MEDIUM", 
    "SMALL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.AttachmentSlotDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "applyType", 
    "attachNode", 
    "compatibleModels", 
    "enableVisTunnel", 
    "hangerId", 
    "hangerRotation", 
    "hiddenForUser", 
    "position", 
    "rotation", 
    "scale", 
    "scaleFactorId", 
    "size", 
    "slotId", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.AttachmentSlotDescription.scaleFactorId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.AttachmentSlotDescription"
}

### items.components.shared_components.AutoreloaderSurgeParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_MAX_CHARGES", 
    "_MIN_CHARGES", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "chargeTimeSFullClip", 
    "chargeTimeSRegular", 
    "getDefaultMechanicsMiscAttributes", 
    "maxCharges", 
    "reloadTime", 
    "startCharges"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.AutoreloaderSurgeParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.AutoreloaderSurgeParams", 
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
    "first_line": 1818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.AutoreloaderSurgeParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.AutoreloaderSurgeParams", 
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
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.AutoreloaderSurgeParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.AutoreloaderSurgeParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.AuxiliaryRocketLauncherParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_readMechanicsParams", 
    "isActiveMechanics"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.components.shared_components.AuxiliaryRocketLauncherParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.AuxiliaryRocketLauncherParams", 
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
    "first_line": 2646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.AuxiliaryRocketLauncherParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.AuxiliaryRocketLauncherParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.BattleFuryParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "duration", 
    "gainPerHit", 
    "gainPerKill", 
    "getDefaultMechanicsMiscAttributes", 
    "maxLevel", 
    "reloadSpdBonus"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.BattleFuryParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.BattleFuryParams", 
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
    "first_line": 1196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.BattleFuryParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.BattleFuryParams", 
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
    "first_line": 1180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.BattleFuryParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.BattleFuryParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.BustleFeedParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "activationTime", 
    "animationTime", 
    "bustleShotDamageBonusShell0", 
    "bustleShotDamageBonusShell1", 
    "bustleShotReloadFactor", 
    "bustleShotsIndices", 
    "deactivationTime", 
    "getBustleShotDamageBonusShell", 
    "getDefaultMechanicsMiscAttributes", 
    "modifiers"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.BustleFeedParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.BustleFeedParams", 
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
    "first_line": 2806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.BustleFeedParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.BustleFeedParams", 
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
    "first_line": 2779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.BustleFeedParams.getBustleShotDamageBonusShell

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.BustleFeedParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.BustleFeedParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.BustleFeedParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.Camouflage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Camouflage(tiling, exclusionMask, density, aoTextureSize)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "aoTextureSize", 
    "density", 
    "exclusionMask", 
    "tiling"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.Camouflage._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.Camouflage", 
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

### items.components.shared_components.Camouflage._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Camouflage object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.Camouflage", 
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

### items.components.shared_components.Camouflage._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Camouflage object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.Camouflage", 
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

### items.components.shared_components.Camouflage.aoTextureSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.Camouflage"
}

### items.components.shared_components.Camouflage.density

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.Camouflage"
}

### items.components.shared_components.Camouflage.exclusionMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.Camouflage"
}

### items.components.shared_components.Camouflage.tiling

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.Camouflage"
}

### items.components.shared_components.ChargeShotParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "damageFactorsPerLevel", 
    "getDefaultMechanicsMiscAttributes", 
    "maxLevel", 
    "shotBlockTime", 
    "timePerLevel"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.ChargeShotParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ChargeShotParams", 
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
    "first_line": 1618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ChargeShotParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ChargeShotParams", 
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
    "first_line": 1597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ChargeShotParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ChargeShotParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ChargeableBurstParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "burstDispersionFactor", 
    "getDefaultMechanicsMiscAttributes", 
    "isActiveMechanics", 
    "penetrationCount"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.components.shared_components.ChargeableBurstParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ChargeableBurstParams", 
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
    "first_line": 1529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ChargeableBurstParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ChargeableBurstParams", 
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
    "first_line": 1507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ChargeableBurstParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ChargeableBurstParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ChargeableBurstParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ChargeableBurstParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ConcentrationModeParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "deployTime", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "reloadTime"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.ConcentrationModeParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ConcentrationModeParams", 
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
    "first_line": 957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ConcentrationModeParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ConcentrationModeParams", 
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
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ConcentrationModeParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ConcentrationModeParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.CrestMovingParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "MECHANICS_NAME"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.CustomizationSlotDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "anchorDirection", 
    "anchorPosition", 
    "applyTo", 
    "slotId", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.DEBUFFS_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AMMOBAY", 
    "COMMANDER", 
    "DRIVER", 
    "FIRE", 
    "GUNNER1", 
    "GUNNER2", 
    "LOADER1", 
    "LOADER2", 
    "OVERTURN", 
    "RADIOMAN1", 
    "RADIOMAN2", 
    "STUN", 
    "_NAME_TO_IDX", 
    "getIdx"
  ], 
  "bases": []
}

### items.components.shared_components.DEBUFFS_TYPES.getIdx

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.DEBUFFS_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.DEFAULT_CAMOUFLAGE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "tiling", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "exclusionMask", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "density", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "aoTextureSize", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "items.components.shared_components.Camouflage"
}

### items.components.shared_components.DEFAULT_MATERIAL_INFO

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    {
      "name": "kind", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "armor", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "extra", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "multipleExtra", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "vehicleDamageFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "useArmorHomogenization", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "useHitAngle", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "useAntifragmentationLining", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "mayRicochet", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "collideOnceOnly", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "checkCaliberForRicochet", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "checkCaliberForHitAngleNorm", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "damageKind", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "chanceToHitByProjectile", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "chanceToHitByExplosion", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "continueTraceIfNoHit", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "tags", 
      "type": "__builtin__.frozenset"
    }
  ], 
  "class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.DebuffsParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_DebuffsParams__origin", 
    "_readMechanicsParams", 
    "debuffs", 
    "mechanicVariant", 
    "modifiers"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.DebuffsParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.DebuffsParams", 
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
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.DeviceHealth

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "chanceToHit", 
    "healthBurnPerSec", 
    "healthRegenPerSec", 
    "hysteresisHealth", 
    "invulnerable", 
    "maxHealth", 
    "maxRegenHealth", 
    "maxRepairCost", 
    "repairCost", 
    "repairSpeedLimiter", 
    "repairTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.DeviceHealth.maxRepairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.DeviceHealth"
}

### items.components.shared_components.EMPTY_CAMOUFLAGE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "tiling", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exclusionMask", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "density", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "aoTextureSize", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "items.components.shared_components.Camouflage"
}

### items.components.shared_components.EmblemSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EmblemSlot(rayStart, rayEnd, rayUp, size, hideIfDamaged, type, isMirrored, isUVProportional, emblemId, slotId, applyToFabric, compatibleModels)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "applyToFabric", 
    "compatibleModels", 
    "emblemId", 
    "hideIfDamaged", 
    "isMirrored", 
    "isUVProportional", 
    "rayEnd", 
    "rayStart", 
    "rayUp", 
    "size", 
    "slotId", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.EmblemSlot._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.EmblemSlot", 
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

### items.components.shared_components.EmblemSlot._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EmblemSlot object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.EmblemSlot", 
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

### items.components.shared_components.EmblemSlot._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EmblemSlot object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.EmblemSlot", 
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

### items.components.shared_components.EmblemSlot.applyToFabric

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

### items.components.shared_components.EmblemSlot.compatibleModels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

### items.components.shared_components.EmblemSlot.emblemId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

### items.components.shared_components.EmblemSlot.hideIfDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

### items.components.shared_components.EmblemSlot.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

### items.components.shared_components.EmblemSlot.isUVProportional

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

### items.components.shared_components.EmblemSlot.rayEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

### items.components.shared_components.EmblemSlot.rayStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

### items.components.shared_components.EmblemSlot.rayUp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

### items.components.shared_components.EmblemSlot.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

### items.components.shared_components.EmblemSlot.slotId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

### items.components.shared_components.EmblemSlot.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.EmblemSlot"
}

### items.components.shared_components.ExtraShotClipParams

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

### items.components.shared_components.ExtraShotClipParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ExtraShotClipParams", 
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

### items.components.shared_components.ExtraShotClipParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ExtraShotClipParams", 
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

### items.components.shared_components.ExtraShotClipParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ExtraShotClipParams", 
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

### items.components.shared_components.ExtraShotClipParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ExtraShotClipParams", 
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

### items.components.shared_components.ExtraShotClipParams.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ExtraShotClipParams", 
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

### items.components.shared_components.GunMechanicsParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMPONENT_TYPE_ID", 
    "gunInstallationSlot", 
    "setGunInstallationSlot"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.GunMechanicsParams.setGunInstallationSlot

- Kind: method
- Signature: (self, gunInstallationSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.GunMechanicsParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationSlot"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.HEATING_ZONES_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "HIGH", 
    "IDLE", 
    "LOW", 
    "MEDIUM", 
    "toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.HEATING_ZONES_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.HEATING_ZONES_GUN_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.HeatingZonesGunParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "ZONE_STATE", 
    "_readMechanicsParams", 
    "isActiveMechanics", 
    "zones"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.components.shared_components.HeatingZonesGunParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.HeatingZonesGunParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "section", 
      "readModifiers"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.HeatingZonesGunParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.HeatingZonesGunParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.I18nComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_I18nComponent__converted", 
    "_I18nComponent__description", 
    "_I18nComponent__longDescriptionSpecial", 
    "_I18nComponent__longFilterAlertSpecial", 
    "_I18nComponent__shortDescriptionSpecial", 
    "_I18nComponent__shortFilterAlertSpecial", 
    "_I18nComponent__shortString", 
    "_I18nComponent__userString", 
    "description", 
    "longDescriptionSpecial", 
    "longFilterAlertSpecial", 
    "shortDescriptionSpecial", 
    "shortFilterAlertSpecial", 
    "shortString", 
    "userString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.I18nComponent.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

### items.components.shared_components.I18nComponent.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

### items.components.shared_components.I18nComponent.longFilterAlertSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

### items.components.shared_components.I18nComponent.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

### items.components.shared_components.I18nComponent.shortFilterAlertSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

### items.components.shared_components.I18nComponent.shortString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

### items.components.shared_components.I18nComponent.userString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nComponent"
}

### items.components.shared_components.I18nExposedComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_I18nExposedComponent__descriptionKey", 
    "_I18nExposedComponent__longDescriptionSpecialKey", 
    "_I18nExposedComponent__name", 
    "_I18nExposedComponent__shortDescriptionSpecialKey", 
    "_I18nExposedComponent__userKey", 
    "descriptionKey", 
    "longDescriptionSpecialKey", 
    "name", 
    "shortDescriptionSpecialKey", 
    "userKey"
  ], 
  "bases": [
    "items.components.shared_components.I18nComponent"
  ]
}

### items.components.shared_components.I18nExposedComponent.descriptionKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nExposedComponent"
}

### items.components.shared_components.I18nExposedComponent.longDescriptionSpecialKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nExposedComponent"
}

### items.components.shared_components.I18nExposedComponent.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nExposedComponent"
}

### items.components.shared_components.I18nExposedComponent.shortDescriptionSpecialKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nExposedComponent"
}

### items.components.shared_components.I18nExposedComponent.userKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nExposedComponent"
}

### items.components.shared_components.I18nString

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_I18nString__converted", 
    "_I18nString__value", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.I18nString.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.I18nString"
}

### items.components.shared_components.IS_BOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.shared_components.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.shared_components.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.shared_components.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.shared_components.ITEM_TYPES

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

### items.components.shared_components.ImprovedRammingParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "damageBonusBasicFactor", 
    "damageBonusChangeFactor", 
    "damageBonusStageSize", 
    "damageValueToShowAnimation", 
    "effectSpeedThreshold", 
    "getDefaultMechanicsMiscAttributes", 
    "reductionDamageBonusBasicFactor", 
    "reductionDamageBonusChangeFactor", 
    "reductionDamageBonusStageSize", 
    "trackDamageBonusBasicFactor", 
    "trackDamageBonusChangeFactor", 
    "trackDamageBonusStageSize"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.ImprovedRammingParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ImprovedRammingParams", 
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
    "first_line": 1047, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ImprovedRammingParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ImprovedRammingParams", 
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
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ImprovedRammingParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ImprovedRammingParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ImpulseData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ImpulseData(magnitude, applyPoint, duration)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "applyPoint", 
    "duration", 
    "magnitude"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.ImpulseData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ImpulseData", 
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

### items.components.shared_components.ImpulseData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ImpulseData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ImpulseData", 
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

### items.components.shared_components.ImpulseData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ImpulseData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ImpulseData", 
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

### items.components.shared_components.ImpulseData.applyPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ImpulseData"
}

### items.components.shared_components.ImpulseData.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ImpulseData"
}

### items.components.shared_components.ImpulseData.magnitude

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ImpulseData"
}

### items.components.shared_components.KMH_TO_MS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.shared_components.LOG_WARNING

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

### items.components.shared_components.LodSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

LodSettings(maxLodDistance, maxPriority)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "maxLodDistance", 
    "maxPriority"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.LodSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.LodSettings", 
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

### items.components.shared_components.LodSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new LodSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.LodSettings", 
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

### items.components.shared_components.LodSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new LodSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.LodSettings", 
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

### items.components.shared_components.LodSettings.maxLodDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.LodSettings"
}

### items.components.shared_components.LodSettings.maxPriority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.LodSettings"
}

### items.components.shared_components.LowChargeShotParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "almostFinishedTime", 
    "getDefaultMechanicsMiscAttributes", 
    "reloadTimeCoefficient"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.components.shared_components.LowChargeShotParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.LowChargeShotParams", 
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
    "first_line": 1564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.LowChargeShotParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.LowChargeShotParams", 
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
    "first_line": 1549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.LowChargeShotParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.LowChargeShotParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MaterialInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MaterialInfo(kind, armor, extra, multipleExtra, vehicleDamageFactor, useArmorHomogenization, useHitAngle, useAntifragmentationLining, mayRicochet, collideOnceOnly, checkCaliberForRicochet, checkCaliberForHitAngleNorm, damageKind, chanceToHitByProjectile, chanceToHitByExplosion, continueTraceIfNoHit, tags)

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "armor", 
    "chanceToHitByExplosion", 
    "chanceToHitByProjectile", 
    "checkCaliberForHitAngleNorm", 
    "checkCaliberForRicochet", 
    "collideOnceOnly", 
    "continueTraceIfNoHit", 
    "damageKind", 
    "extra", 
    "kind", 
    "mayRicochet", 
    "multipleExtra", 
    "tags", 
    "useAntifragmentationLining", 
    "useArmorHomogenization", 
    "useHitAngle", 
    "vehicleDamageFactor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.MaterialInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MaterialInfo", 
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

### items.components.shared_components.MaterialInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MaterialInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MaterialInfo", 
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

### items.components.shared_components.MaterialInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MaterialInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MaterialInfo", 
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

### items.components.shared_components.MaterialInfo.armor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.chanceToHitByExplosion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 14

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.chanceToHitByProjectile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 13

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.checkCaliberForHitAngleNorm

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.checkCaliberForRicochet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.collideOnceOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.continueTraceIfNoHit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 15

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.damageKind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 12

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.extra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.kind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.mayRicochet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.multipleExtra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 16

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.useAntifragmentationLining

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.useArmorHomogenization

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.useHitAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MaterialInfo.vehicleDamageFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MaterialInfo"
}

### items.components.shared_components.MechanicsParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "COMPONENT_TYPE_ID", 
    "MECHANICS_NAME", 
    "_MechanicsParams__origin", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "_saveOrigin", 
    "applyDynModifiersToMechanics", 
    "applyMiscAttrToMechanics", 
    "createMechanicsParamsOrigin", 
    "getDefaultMechanicsMiscAttributes", 
    "getMechanicsMiscAttributes", 
    "getSubClasses", 
    "isActiveMechanics", 
    "mechanicVariant", 
    "modifiers", 
    "readMechanicsParams", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.MechanicsParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MechanicsParams", 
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
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MechanicsParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MechanicsParams", 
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
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MechanicsParams._saveOrigin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MechanicsParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MechanicsParams.applyDynModifiersToMechanics

- Kind: method
- Signature: (self, dynModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MechanicsParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dynModifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MechanicsParams.applyMiscAttrToMechanics

- Kind: method
- Signature: (self, miscAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MechanicsParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "miscAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MechanicsParams.createMechanicsParamsOrigin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MechanicsParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MechanicsParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MechanicsParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MechanicsParams.getMechanicsMiscAttributes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MechanicsParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MechanicsParams.getSubClasses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MechanicsParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "uniqueParamNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MechanicsParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MechanicsParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MechanicsParams.readMechanicsParams

- Kind: method
- Signature: (cls, xmlCtx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MechanicsParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "xmlCtx", 
      "section", 
      "readModifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MechanicsParams.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MechanicsParams", 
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
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.MiscSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MiscSlot(type, slotId, position, rotation, attachNode)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachNode", 
    "position", 
    "rotation", 
    "slotId", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.MiscSlot._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MiscSlot", 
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

### items.components.shared_components.MiscSlot._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MiscSlot object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MiscSlot", 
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

### items.components.shared_components.MiscSlot._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MiscSlot object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.MiscSlot", 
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

### items.components.shared_components.MiscSlot.attachNode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MiscSlot"
}

### items.components.shared_components.MiscSlot.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MiscSlot"
}

### items.components.shared_components.MiscSlot.rotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MiscSlot"
}

### items.components.shared_components.MiscSlot.slotId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MiscSlot"
}

### items.components.shared_components.MiscSlot.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.MiscSlot"
}

### items.components.shared_components.ModelStatesPaths

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ModelStatesPaths__destroyed", 
    "_ModelStatesPaths__exploded", 
    "_ModelStatesPaths__undamaged", 
    "destroyed", 
    "exploded", 
    "getPathByStateName", 
    "undamaged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.ModelStatesPaths.destroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ModelStatesPaths"
}

### items.components.shared_components.ModelStatesPaths.exploded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ModelStatesPaths"
}

### items.components.shared_components.ModelStatesPaths.getPathByStateName

- Kind: method
- Signature: (self, stateName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ModelStatesPaths", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ModelStatesPaths.undamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ModelStatesPaths"
}

### items.components.shared_components.NodesAndGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

NodesAndGroups(nodes, groups, activePostmortem, lodSettings)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "activePostmortem", 
    "groups", 
    "lodSettings", 
    "nodes"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.NodesAndGroups._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.NodesAndGroups", 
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

### items.components.shared_components.NodesAndGroups._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new NodesAndGroups object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.NodesAndGroups", 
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

### items.components.shared_components.NodesAndGroups._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new NodesAndGroups object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.NodesAndGroups", 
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

### items.components.shared_components.NodesAndGroups.activePostmortem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.NodesAndGroups"
}

### items.components.shared_components.NodesAndGroups.groups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.NodesAndGroups"
}

### items.components.shared_components.NodesAndGroups.lodSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.NodesAndGroups"
}

### items.components.shared_components.NodesAndGroups.nodes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.NodesAndGroups"
}

### items.components.shared_components.ObjectSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ObjectSlot(name, type, position, rotation)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "position", 
    "rotation", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.ObjectSlot._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ObjectSlot", 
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

### items.components.shared_components.ObjectSlot._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ObjectSlot object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ObjectSlot", 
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

### items.components.shared_components.ObjectSlot._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ObjectSlot object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ObjectSlot", 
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

### items.components.shared_components.ObjectSlot.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ObjectSlot"
}

### items.components.shared_components.ObjectSlot.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ObjectSlot"
}

### items.components.shared_components.ObjectSlot.rotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ObjectSlot"
}

### items.components.shared_components.ObjectSlot.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.ObjectSlot"
}

### items.components.shared_components.OverheatGunParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "coolingPerSecFactor", 
    "getDefaultMechanicsMiscAttributes", 
    "isActiveMechanics", 
    "tempOverheatOffThreshold", 
    "tempOverheatOnThreshold", 
    "tempOverheatWarnThreshold"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.components.shared_components.OverheatGunParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.OverheatGunParams", 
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
    "first_line": 2213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.OverheatGunParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.OverheatGunParams", 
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
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.OverheatGunParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.OverheatGunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.OverheatGunParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.OverheatGunParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.OverheatStacksParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_OverheatStacksParams__clampAimLevelBonus", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "aimBonus", 
    "aimLevelBonus", 
    "applyMiscAttrToMechanics", 
    "configure", 
    "coolingTime", 
    "delayTimerDuration", 
    "dmgBonus", 
    "dmgLevelBonus", 
    "gainMaxSpd", 
    "gainTime", 
    "getDefaultMechanicsMiscAttributes", 
    "heatingTime", 
    "levelDec", 
    "levelInc", 
    "levelMax"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.OverheatStacksParams._OverheatStacksParams__clampAimLevelBonus

- Kind: method
- Signature: (aimLevelBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.OverheatStacksParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "aimLevelBonus"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.OverheatStacksParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.OverheatStacksParams", 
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
    "first_line": 1697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.OverheatStacksParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.OverheatStacksParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "section", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.OverheatStacksParams.applyMiscAttrToMechanics

- Kind: method
- Signature: (self, miscAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.OverheatStacksParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "miscAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.OverheatStacksParams.configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.OverheatStacksParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.OverheatStacksParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.OverheatStacksParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.PillboxSiegeModeParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "getDefaultMechanicsMiscAttributes", 
    "switchDriveToPillboxTime", 
    "switchPillboxToDriveTime", 
    "switchPillboxToSiegeTime", 
    "switchSiegeToPillboxTime"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.PillboxSiegeModeParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PillboxSiegeModeParams", 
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
    "first_line": 1252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.PillboxSiegeModeParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PillboxSiegeModeParams", 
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
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.PillboxSiegeModeParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PillboxSiegeModeParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.PowerModeParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_VEHICLE_PARAMS", 
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "accelerationFactor", 
    "attenuationFactor", 
    "getDefaultMechanicsMiscAttributes", 
    "gracePeriod", 
    "modeDuration", 
    "modeThreshold", 
    "speedThreshold", 
    "vehicleParams"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.PowerModeParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PowerModeParams", 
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
    "first_line": 1124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.PowerModeParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PowerModeParams", 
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
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.PowerModeParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PowerModeParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1082, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ProjectionDecalSlotDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "anchorShift", 
    "canBeMirroredVertically", 
    "clipAngle", 
    "compatibleModels", 
    "doubleSided", 
    "hiddenForUser", 
    "itemId", 
    "modificationOrder", 
    "options", 
    "position", 
    "rotation", 
    "scale", 
    "scaleFactors", 
    "showOn", 
    "slotId", 
    "tags", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.PropellantGunDamageFactors

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "maxFactor", 
    "minFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.PropellantGunParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_MAX_STAGES", 
    "_PropellantGunParams__applyDamageFactor", 
    "_applyMechanicsAttrs", 
    "_readChargeStages", 
    "_readMechanicsParams", 
    "applyDynModifiersToMechanics", 
    "chargeDelay", 
    "chargeSpendingAfterShot", 
    "chargeStages", 
    "chargingPerSec", 
    "dischargingPerSec", 
    "forbiddenShells", 
    "getDefaultMechanicsMiscAttributes", 
    "maxCharge", 
    "maxOvercharge", 
    "overchargeSwitchCooldown", 
    "shouldPauseOnReload"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.components.shared_components.PropellantGunParams._PropellantGunParams__applyDamageFactor

- Kind: method
- Signature: (self, factorType, value, isOvercharge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PropellantGunParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "factorType", 
      "value", 
      "isOvercharge"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.PropellantGunParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PropellantGunParams", 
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
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.PropellantGunParams._readChargeStages

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PropellantGunParams", 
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
    "first_line": 2482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.PropellantGunParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PropellantGunParams", 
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
    "first_line": 2463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.PropellantGunParams.applyDynModifiersToMechanics

- Kind: method
- Signature: (self, dynModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PropellantGunParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dynModifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.PropellantGunParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PropellantGunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.PropellantGunParams.maxCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.PropellantGunParams"
}

### items.components.shared_components.PropellantGunParams.maxOvercharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.PropellantGunParams"
}

### items.components.shared_components.PropellantGunStage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PropellantGunStage(maxCharge, modifiers, isOvercharge, damageFactorLimits)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "damageFactorLimits", 
    "isOvercharge", 
    "maxCharge", 
    "modifiers"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.PropellantGunStage._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PropellantGunStage", 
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

### items.components.shared_components.PropellantGunStage._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PropellantGunStage object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PropellantGunStage", 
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

### items.components.shared_components.PropellantGunStage._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PropellantGunStage object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.PropellantGunStage", 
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

### items.components.shared_components.PropellantGunStage.damageFactorLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.PropellantGunStage"
}

### items.components.shared_components.PropellantGunStage.isOvercharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.PropellantGunStage"
}

### items.components.shared_components.PropellantGunStage.maxCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.PropellantGunStage"
}

### items.components.shared_components.PropellantGunStage.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.PropellantGunStage"
}

### items.components.shared_components.RechargeableNitroParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_RechargeableNitroParams__applyMulModifier", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "addMaxSpeedForwardBonus", 
    "addRotationSpeedBonus", 
    "cooldown", 
    "deployTime", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "impulse", 
    "reloadTime", 
    "threshold"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.RechargeableNitroParams._RechargeableNitroParams__applyMulModifier

- Kind: method
- Signature: (self, modifierType, modifierName, bonusValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.RechargeableNitroParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "modifierType", 
      "modifierName", 
      "bonusValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.RechargeableNitroParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.RechargeableNitroParams", 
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
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.RechargeableNitroParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.RechargeableNitroParams", 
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
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.RechargeableNitroParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.RechargeableNitroParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ReflectionMetaclass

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

### items.components.shared_components.RocketAccelerationParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "deployTime", 
    "duration", 
    "impulse", 
    "kpi", 
    "modifiers", 
    "reloadTime", 
    "reuseCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.SIGHT_POINTER_COMMON_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ANIMATION_DELAY", 
    "MIN_ACTIVE_DURATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.SecondaryGunParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_generateMechanicMiscAttributes", 
    "_readMechanicsParams", 
    "dependentOnMainGun", 
    "getDefaultMechanicsMiscAttributes", 
    "getMechanicsMiscAttributes", 
    "initiationTime", 
    "isActiveMechanics"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.components.shared_components.SecondaryGunParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SecondaryGunParams", 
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
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SecondaryGunParams._generateMechanicMiscAttributes

- Kind: method
- Signature: (gunDescr=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SecondaryGunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gunDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SecondaryGunParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SecondaryGunParams", 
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
    "first_line": 1443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SecondaryGunParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SecondaryGunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SecondaryGunParams.getMechanicsMiscAttributes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SecondaryGunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SecondaryGunParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SecondaryGunParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ShellCalibrationBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "dmgBonus", 
    "modifiers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.ShellCalibrationParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "applyDynModifiersToMechanics", 
    "forbiddenShells", 
    "getDefaultMechanicsMiscAttributes", 
    "isActiveMechanics", 
    "nonPenBonuses", 
    "penBonuses"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.components.shared_components.ShellCalibrationParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ShellCalibrationParams", 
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
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ShellCalibrationParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ShellCalibrationParams", 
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
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ShellCalibrationParams.applyDynModifiersToMechanics

- Kind: method
- Signature: (self, dynModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ShellCalibrationParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dynModifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ShellCalibrationParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ShellCalibrationParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ShellCalibrationParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ShellCalibrationParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ShellSwitcherParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_readMechanicsParams", 
    "isActiveMechanics", 
    "modifiedShells"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.components.shared_components.ShellSwitcherParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ShellSwitcherParams", 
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
    "first_line": 2664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.ShellSwitcherParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.ShellSwitcherParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SightPointerAbilityStage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SightPointerAbilityStage(id, duration, angle, visionModifiers, vehicleModifiers)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "angle", 
    "duration", 
    "id", 
    "vehicleModifiers", 
    "visionModifiers"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.SightPointerAbilityStage._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SightPointerAbilityStage", 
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

### items.components.shared_components.SightPointerAbilityStage._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SightPointerAbilityStage object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SightPointerAbilityStage", 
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

### items.components.shared_components.SightPointerAbilityStage._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SightPointerAbilityStage object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SightPointerAbilityStage", 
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

### items.components.shared_components.SightPointerAbilityStage.angle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

### items.components.shared_components.SightPointerAbilityStage.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

### items.components.shared_components.SightPointerAbilityStage.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

### items.components.shared_components.SightPointerAbilityStage.vehicleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

### items.components.shared_components.SightPointerAbilityStage.visionModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SightPointerAbilityStage"
}

### items.components.shared_components.SightPointerParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_MAX_STAGES", 
    "_MIN_DURATION", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "_readStages", 
    "activeStages", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "initialDeployTime", 
    "reloadTime", 
    "selfReveal", 
    "selfRevealVisionTime", 
    "sightPointerStages"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.SightPointerParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SightPointerParams", 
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
    "first_line": 2879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SightPointerParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SightPointerParams", 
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
    "first_line": 2889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SightPointerParams._readStages

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SightPointerParams", 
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
    "first_line": 2935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SightPointerParams.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SightPointerParams"
}

### items.components.shared_components.SightPointerParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SightPointerParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SoftException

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

### items.components.shared_components.SpecBoostModeParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_readMechanicsParams", 
    "deployTime", 
    "duration", 
    "reloadTime"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.SpecBoostModeParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SpecBoostModeParams", 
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
    "first_line": 3026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SpeedTriggerData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SpeedTriggerData(enableSpeed, hysteresisSpeed)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "enableSpeed", 
    "hysteresisSpeed"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.SpeedTriggerData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SpeedTriggerData", 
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

### items.components.shared_components.SpeedTriggerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SpeedTriggerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SpeedTriggerData", 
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

### items.components.shared_components.SpeedTriggerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SpeedTriggerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SpeedTriggerData", 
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

### items.components.shared_components.SpeedTriggerData.enableSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SpeedTriggerData"
}

### items.components.shared_components.SpeedTriggerData.hysteresisSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SpeedTriggerData"
}

### items.components.shared_components.StagedJetBoostersParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readCustomRotationPoints", 
    "_readMechanicsParams", 
    "customRotationPoints", 
    "deployTime", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "impulse", 
    "impulseSpeedLimits", 
    "modifiers", 
    "reloadTime", 
    "reuseCount"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.StagedJetBoostersParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.StagedJetBoostersParams", 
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
    "first_line": 2352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.StagedJetBoostersParams._readCustomRotationPoints

- Kind: method
- Signature: (cls, ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.StagedJetBoostersParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ctx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.StagedJetBoostersParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.StagedJetBoostersParams", 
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
    "first_line": 2298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.StagedJetBoostersParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.StagedJetBoostersParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.StanceDanceParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "activeFightAccuracyBonus", 
    "activeFightAfterShotDispersionBonus", 
    "activeFightAimSpeedBonus", 
    "activeFightCost", 
    "activeFightDuration", 
    "activeFightReloadSpdBonus", 
    "activeFightStabilizeBonus", 
    "activeTurboBkwdSpdBonusKmh", 
    "activeTurboCost", 
    "activeTurboDuration", 
    "activeTurboEnginePowerBonus", 
    "activeTurboFwdSpdBonusKmh", 
    "activeTurboRammingDmgBonus", 
    "activeTurboRotationSpeedDebuff", 
    "gainEnergyTime", 
    "gainFightEnergyPoints", 
    "gainTurboEnergyBonusPoints", 
    "gainTurboEnergyPoints", 
    "gainTurboEnergySpdLimitKmh", 
    "getDefaultMechanicsMiscAttributes", 
    "impulse", 
    "maxEnergy", 
    "passiveFightEnergyBonusPerHit", 
    "passiveTurboAccuracyDebuff", 
    "passiveTurboAfterShotDispersionDebuff", 
    "passiveTurboAimSpeedDebuff", 
    "passiveTurboBkwdSpdBonusKmh", 
    "passiveTurboEnginePowerBonus", 
    "passiveTurboFwdSpdBonusKmh", 
    "passiveTurboStabilizeDebuff", 
    "timeSwitchStance"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.StanceDanceParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.StanceDanceParams", 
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
    "first_line": 2020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.StanceDanceParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.StanceDanceParams", 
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
    "first_line": 1934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.StanceDanceParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.StanceDanceParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.StationaryReloadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "finishingDelay", 
    "finishingSpeedFactor", 
    "fixAngles", 
    "getDefaultMechanicsMiscAttributes", 
    "preparingDelay", 
    "preparingSpeedFactor"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.components.shared_components.StationaryReloadParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.StationaryReloadParams", 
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
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.StationaryReloadParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.StationaryReloadParams", 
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
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.StationaryReloadParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.StationaryReloadParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SupportWeaponParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_readMechanicsParams", 
    "isActiveMechanics"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.SupportWeaponParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SupportWeaponParams", 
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
    "first_line": 1489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SupportWeaponParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SupportWeaponParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.SwingingSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SwingingSettings(lodDist, sensitivityToImpulse, pitchParams, rollParams)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "lodDist", 
    "pitchParams", 
    "rollParams", 
    "sensitivityToImpulse"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.SwingingSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SwingingSettings", 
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

### items.components.shared_components.SwingingSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SwingingSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SwingingSettings", 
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

### items.components.shared_components.SwingingSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SwingingSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.SwingingSettings", 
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

### items.components.shared_components.SwingingSettings.lodDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SwingingSettings"
}

### items.components.shared_components.SwingingSettings.pitchParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SwingingSettings"
}

### items.components.shared_components.SwingingSettings.rollParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SwingingSettings"
}

### items.components.shared_components.SwingingSettings.sensitivityToImpulse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.SwingingSettings"
}

### items.components.shared_components.TargetDesignatorParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_TargetDesignatorParams__origin", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "cooldownTime", 
    "damageIncomeFactor", 
    "deployTime", 
    "getDefaultMechanicsMiscAttributes", 
    "mechanicVariant", 
    "modifiers", 
    "spottedMarkedTime", 
    "unspottedMarkedTime"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.TargetDesignatorParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TargetDesignatorParams", 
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
    "first_line": 1757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.TargetDesignatorParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TargetDesignatorParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "section", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.TargetDesignatorParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TargetDesignatorParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 1748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.TemperatureGunParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "coolingDelay", 
    "coolingPerSec", 
    "getDefaultMechanicsMiscAttributes", 
    "heatingPerShot", 
    "maxTemperature", 
    "thermalStates"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.components.shared_components.TemperatureGunParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TemperatureGunParams", 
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
    "first_line": 2153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.TemperatureGunParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TemperatureGunParams", 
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
    "first_line": 2141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.TemperatureGunParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TemperatureGunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.TemperatureGunParams.maxTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.TemperatureGunParams"
}

### items.components.shared_components.TemperatureGunThermalState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TemperatureGunThermalState(temperature, modifiers)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modifiers", 
    "temperature"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.TemperatureGunThermalState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TemperatureGunThermalState", 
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

### items.components.shared_components.TemperatureGunThermalState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TemperatureGunThermalState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TemperatureGunThermalState", 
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

### items.components.shared_components.TemperatureGunThermalState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TemperatureGunThermalState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TemperatureGunThermalState", 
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

### items.components.shared_components.TemperatureGunThermalState.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.TemperatureGunThermalState"
}

### items.components.shared_components.TemperatureGunThermalState.temperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.TemperatureGunThermalState"
}

### items.components.shared_components.TemperatureGunThermalStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_MAX_THERMAL_STATES", 
    "readThermalStates", 
    "states", 
    "thermalStateHysteresis"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.TemperatureGunThermalStates.readThermalStates

- Kind: method
- Signature: (cls, ctx, section, readModifiers, mechanicName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TemperatureGunThermalStates", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "ctx", 
      "section", 
      "readModifiers", 
      "mechanicName"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.TickedImpulseData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TickedImpulseData(cooldown, magnitudePerTick, applyPoint)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "applyPoint", 
    "cooldown", 
    "magnitudePerTick"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.shared_components.TickedImpulseData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TickedImpulseData", 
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

### items.components.shared_components.TickedImpulseData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TickedImpulseData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TickedImpulseData", 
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

### items.components.shared_components.TickedImpulseData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TickedImpulseData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.shared_components.TickedImpulseData", 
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

### items.components.shared_components.TickedImpulseData.applyPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.TickedImpulseData"
}

### items.components.shared_components.TickedImpulseData.cooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.TickedImpulseData"
}

### items.components.shared_components.TickedImpulseData.magnitudePerTick

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shared_components.TickedImpulseData"
}

### items.components.shared_components.VehicleMechanic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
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
    "SPEC_BOOST_MODE", 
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
    "WHEELED_DASH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "find"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### items.components.shared_components.VehicleMechanic.find

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.VehicleMechanic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_mechanics_types.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.WheeledDashParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "deployTime", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "readReloadTimeBoostData", 
    "reloadTime", 
    "speedReloadTimeFactor", 
    "speedTrigger", 
    "tickedImpulse"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### items.components.shared_components.WheeledDashParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.WheeledDashParams", 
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
    "first_line": 2623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.WheeledDashParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.WheeledDashParams", 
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
    "first_line": 2589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.WheeledDashParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.WheeledDashParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.WheeledDashParams.readReloadTimeBoostData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.shared_components.WheeledDashParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "section", 
      "subsection"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "reloadTimeBoost"
    ], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components._I18nConvertedFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DESCRIPTION", 
    "LONG_DESCRIPTION_SPECIAL", 
    "LONG_FILTER_ALERT_SPECIAL", 
    "SHORT_DESCRIPTION_SPECIAL", 
    "SHORT_FILTER_ALERT_SPECIAL", 
    "SHORT_STRING", 
    "UNDEFINED", 
    "USER_STRING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shared_components.addMechanicsParamsAttrs

- Kind: function
- Signature: (attrsSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "attrsSet"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 3039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.isclose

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
    "code_flags": 16451, 
    "defaults": [
      "1e-09", 
      "0.0"
    ], 
    "filename": "scripts/common/items/attributes_helpers.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.lmap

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

### items.components.shared_components.lzip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]\n\nReturn a list of tuples, where each tuple contains the i-th element\nfrom each of the argument sequences.  The returned list is truncated\nin length to the length of the shortest argument sequence.", 
    "kind": "native_callable"
  }
}

### items.components.shared_components.namedtuple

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

### items.components.shared_components.partial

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

### items.components.shared_components.radians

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

### items.components.shared_components.readImpulseData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "section", 
      "subsection"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "impulse"
    ], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.readMechanicVariant

- Kind: function
- Signature: (xmlCtx, section, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "mechanic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_mechanics_types.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.readShellCDsByName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "section", 
      "subsection"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "shells"
    ], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.readTickedImpulseData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "section", 
      "subsection"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "tickedImpulse"
    ], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.shared_components.reflectedNamedTuple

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

### items.components.shared_components.viewitems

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

### items.components.shared_components.with_metaclass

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

### items.components.shared_components.xrange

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.shared_components.AccuracyStacksParams — DECLARES_METHOD → items.components.shared_components.AccuracyStacksParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.AccuracyStacksParams — DECLARES_METHOD → items.components.shared_components.AccuracyStacksParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.AccuracyStacksParams — DECLARES_METHOD → items.components.shared_components.AccuracyStacksParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.AccuracyStacksParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.AttachmentSize — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.AttachmentSlotDescription — DECLARES_PROPERTY → items.components.shared_components.AttachmentSlotDescription.scaleFactorId (Runtime property descriptor)
- items.components.shared_components.AttachmentSlotDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.AutoreloaderSurgeParams — DECLARES_METHOD → items.components.shared_components.AutoreloaderSurgeParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.AutoreloaderSurgeParams — DECLARES_METHOD → items.components.shared_components.AutoreloaderSurgeParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.AutoreloaderSurgeParams — DECLARES_METHOD → items.components.shared_components.AutoreloaderSurgeParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.AutoreloaderSurgeParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.AuxiliaryRocketLauncherParams — DECLARES_METHOD → items.components.shared_components.AuxiliaryRocketLauncherParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.AuxiliaryRocketLauncherParams — DECLARES_METHOD → items.components.shared_components.AuxiliaryRocketLauncherParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.AuxiliaryRocketLauncherParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.BattleFuryParams — DECLARES_METHOD → items.components.shared_components.BattleFuryParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.BattleFuryParams — DECLARES_METHOD → items.components.shared_components.BattleFuryParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.BattleFuryParams — DECLARES_METHOD → items.components.shared_components.BattleFuryParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.BattleFuryParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.BustleFeedParams — DECLARES_METHOD → items.components.shared_components.BustleFeedParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.BustleFeedParams — DECLARES_METHOD → items.components.shared_components.BustleFeedParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.BustleFeedParams — DECLARES_METHOD → items.components.shared_components.BustleFeedParams.getBustleShotDamageBonusShell (Runtime class dictionary)
- items.components.shared_components.BustleFeedParams — DECLARES_METHOD → items.components.shared_components.BustleFeedParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.BustleFeedParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.Camouflage — DECLARES_METHOD → items.components.shared_components.Camouflage._asdict (Runtime class dictionary)
- items.components.shared_components.Camouflage — DECLARES_METHOD → items.components.shared_components.Camouflage._make (Runtime class dictionary)
- items.components.shared_components.Camouflage — DECLARES_METHOD → items.components.shared_components.Camouflage._replace (Runtime class dictionary)
- items.components.shared_components.Camouflage — DECLARES_PROPERTY → items.components.shared_components.Camouflage.aoTextureSize (Runtime property descriptor)
- items.components.shared_components.Camouflage — DECLARES_PROPERTY → items.components.shared_components.Camouflage.density (Runtime property descriptor)
- items.components.shared_components.Camouflage — DECLARES_PROPERTY → items.components.shared_components.Camouflage.exclusionMask (Runtime property descriptor)
- items.components.shared_components.Camouflage — DECLARES_PROPERTY → items.components.shared_components.Camouflage.tiling (Runtime property descriptor)
- items.components.shared_components.Camouflage — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.ChargeShotParams — DECLARES_METHOD → items.components.shared_components.ChargeShotParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.ChargeShotParams — DECLARES_METHOD → items.components.shared_components.ChargeShotParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ChargeShotParams — DECLARES_METHOD → items.components.shared_components.ChargeShotParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.ChargeShotParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.ChargeableBurstParams — DECLARES_METHOD → items.components.shared_components.ChargeableBurstParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.ChargeableBurstParams — DECLARES_METHOD → items.components.shared_components.ChargeableBurstParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ChargeableBurstParams — DECLARES_METHOD → items.components.shared_components.ChargeableBurstParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.ChargeableBurstParams — DECLARES_METHOD → items.components.shared_components.ChargeableBurstParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.ChargeableBurstParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.ConcentrationModeParams — DECLARES_METHOD → items.components.shared_components.ConcentrationModeParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.ConcentrationModeParams — DECLARES_METHOD → items.components.shared_components.ConcentrationModeParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ConcentrationModeParams — DECLARES_METHOD → items.components.shared_components.ConcentrationModeParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.ConcentrationModeParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.CrestMovingParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.CustomizationSlotDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.DEBUFFS_TYPES — DECLARES_METHOD → items.components.shared_components.DEBUFFS_TYPES.getIdx (Runtime class dictionary)
- items.components.shared_components.DebuffsParams — DECLARES_METHOD → items.components.shared_components.DebuffsParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.DebuffsParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.DeviceHealth — DECLARES_PROPERTY → items.components.shared_components.DeviceHealth.maxRepairCost (Runtime property descriptor)
- items.components.shared_components.DeviceHealth — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.EmblemSlot — DECLARES_METHOD → items.components.shared_components.EmblemSlot._asdict (Runtime class dictionary)
- items.components.shared_components.EmblemSlot — DECLARES_METHOD → items.components.shared_components.EmblemSlot._make (Runtime class dictionary)
- items.components.shared_components.EmblemSlot — DECLARES_METHOD → items.components.shared_components.EmblemSlot._replace (Runtime class dictionary)
- items.components.shared_components.EmblemSlot — DECLARES_PROPERTY → items.components.shared_components.EmblemSlot.applyToFabric (Runtime property descriptor)
- items.components.shared_components.EmblemSlot — DECLARES_PROPERTY → items.components.shared_components.EmblemSlot.compatibleModels (Runtime property descriptor)
- items.components.shared_components.EmblemSlot — DECLARES_PROPERTY → items.components.shared_components.EmblemSlot.emblemId (Runtime property descriptor)
- items.components.shared_components.EmblemSlot — DECLARES_PROPERTY → items.components.shared_components.EmblemSlot.hideIfDamaged (Runtime property descriptor)
- items.components.shared_components.EmblemSlot — DECLARES_PROPERTY → items.components.shared_components.EmblemSlot.isMirrored (Runtime property descriptor)
- items.components.shared_components.EmblemSlot — DECLARES_PROPERTY → items.components.shared_components.EmblemSlot.isUVProportional (Runtime property descriptor)
- items.components.shared_components.EmblemSlot — DECLARES_PROPERTY → items.components.shared_components.EmblemSlot.rayEnd (Runtime property descriptor)
- items.components.shared_components.EmblemSlot — DECLARES_PROPERTY → items.components.shared_components.EmblemSlot.rayStart (Runtime property descriptor)
- items.components.shared_components.EmblemSlot — DECLARES_PROPERTY → items.components.shared_components.EmblemSlot.rayUp (Runtime property descriptor)
- items.components.shared_components.EmblemSlot — DECLARES_PROPERTY → items.components.shared_components.EmblemSlot.size (Runtime property descriptor)
- items.components.shared_components.EmblemSlot — DECLARES_PROPERTY → items.components.shared_components.EmblemSlot.slotId (Runtime property descriptor)
- items.components.shared_components.EmblemSlot — DECLARES_PROPERTY → items.components.shared_components.EmblemSlot.type (Runtime property descriptor)
- items.components.shared_components.EmblemSlot — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.ExtraShotClipParams — DECLARES_METHOD → items.components.shared_components.ExtraShotClipParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.ExtraShotClipParams — DECLARES_METHOD → items.components.shared_components.ExtraShotClipParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ExtraShotClipParams — DECLARES_METHOD → items.components.shared_components.ExtraShotClipParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.ExtraShotClipParams — DECLARES_METHOD → items.components.shared_components.ExtraShotClipParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.ExtraShotClipParams — DECLARES_METHOD → items.components.shared_components.ExtraShotClipParams.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.components.shared_components.ExtraShotClipParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.GunMechanicsParams — DECLARES_METHOD → items.components.shared_components.GunMechanicsParams.setGunInstallationSlot (Runtime class dictionary)
- items.components.shared_components.GunMechanicsParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.HEATING_ZONES_GUN_STATE — DECLARES_METHOD → items.components.shared_components.HEATING_ZONES_GUN_STATE.toString (Runtime class dictionary)
- items.components.shared_components.HEATING_ZONES_GUN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.HeatingZonesGunParams — DECLARES_METHOD → items.components.shared_components.HeatingZonesGunParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.HeatingZonesGunParams — DECLARES_METHOD → items.components.shared_components.HeatingZonesGunParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.HeatingZonesGunParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.I18nComponent — DECLARES_PROPERTY → items.components.shared_components.I18nComponent.description (Runtime property descriptor)
- items.components.shared_components.I18nComponent — DECLARES_PROPERTY → items.components.shared_components.I18nComponent.longDescriptionSpecial (Runtime property descriptor)
- items.components.shared_components.I18nComponent — DECLARES_PROPERTY → items.components.shared_components.I18nComponent.longFilterAlertSpecial (Runtime property descriptor)
- items.components.shared_components.I18nComponent — DECLARES_PROPERTY → items.components.shared_components.I18nComponent.shortDescriptionSpecial (Runtime property descriptor)
- items.components.shared_components.I18nComponent — DECLARES_PROPERTY → items.components.shared_components.I18nComponent.shortFilterAlertSpecial (Runtime property descriptor)
- items.components.shared_components.I18nComponent — DECLARES_PROPERTY → items.components.shared_components.I18nComponent.shortString (Runtime property descriptor)
- items.components.shared_components.I18nComponent — DECLARES_PROPERTY → items.components.shared_components.I18nComponent.userString (Runtime property descriptor)
- items.components.shared_components.I18nComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.I18nExposedComponent — DECLARES_PROPERTY → items.components.shared_components.I18nExposedComponent.descriptionKey (Runtime property descriptor)
- items.components.shared_components.I18nExposedComponent — DECLARES_PROPERTY → items.components.shared_components.I18nExposedComponent.longDescriptionSpecialKey (Runtime property descriptor)
- items.components.shared_components.I18nExposedComponent — DECLARES_PROPERTY → items.components.shared_components.I18nExposedComponent.name (Runtime property descriptor)
- items.components.shared_components.I18nExposedComponent — DECLARES_PROPERTY → items.components.shared_components.I18nExposedComponent.shortDescriptionSpecialKey (Runtime property descriptor)
- items.components.shared_components.I18nExposedComponent — DECLARES_PROPERTY → items.components.shared_components.I18nExposedComponent.userKey (Runtime property descriptor)
- items.components.shared_components.I18nExposedComponent — INHERITS → items.components.shared_components.I18nComponent (Runtime class __bases__)
- items.components.shared_components.I18nString — DECLARES_PROPERTY → items.components.shared_components.I18nString.value (Runtime property descriptor)
- items.components.shared_components.I18nString — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.ImprovedRammingParams — DECLARES_METHOD → items.components.shared_components.ImprovedRammingParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.ImprovedRammingParams — DECLARES_METHOD → items.components.shared_components.ImprovedRammingParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ImprovedRammingParams — DECLARES_METHOD → items.components.shared_components.ImprovedRammingParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.ImprovedRammingParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.ImpulseData — DECLARES_METHOD → items.components.shared_components.ImpulseData._asdict (Runtime class dictionary)
- items.components.shared_components.ImpulseData — DECLARES_METHOD → items.components.shared_components.ImpulseData._make (Runtime class dictionary)
- items.components.shared_components.ImpulseData — DECLARES_METHOD → items.components.shared_components.ImpulseData._replace (Runtime class dictionary)
- items.components.shared_components.ImpulseData — DECLARES_PROPERTY → items.components.shared_components.ImpulseData.applyPoint (Runtime property descriptor)
- items.components.shared_components.ImpulseData — DECLARES_PROPERTY → items.components.shared_components.ImpulseData.duration (Runtime property descriptor)
- items.components.shared_components.ImpulseData — DECLARES_PROPERTY → items.components.shared_components.ImpulseData.magnitude (Runtime property descriptor)
- items.components.shared_components.ImpulseData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.LodSettings — DECLARES_METHOD → items.components.shared_components.LodSettings._asdict (Runtime class dictionary)
- items.components.shared_components.LodSettings — DECLARES_METHOD → items.components.shared_components.LodSettings._make (Runtime class dictionary)
- items.components.shared_components.LodSettings — DECLARES_METHOD → items.components.shared_components.LodSettings._replace (Runtime class dictionary)
- items.components.shared_components.LodSettings — DECLARES_PROPERTY → items.components.shared_components.LodSettings.maxLodDistance (Runtime property descriptor)
- items.components.shared_components.LodSettings — DECLARES_PROPERTY → items.components.shared_components.LodSettings.maxPriority (Runtime property descriptor)
- items.components.shared_components.LodSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.LowChargeShotParams — DECLARES_METHOD → items.components.shared_components.LowChargeShotParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.LowChargeShotParams — DECLARES_METHOD → items.components.shared_components.LowChargeShotParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.LowChargeShotParams — DECLARES_METHOD → items.components.shared_components.LowChargeShotParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.LowChargeShotParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.MaterialInfo — DECLARES_METHOD → items.components.shared_components.MaterialInfo._asdict (Runtime class dictionary)
- items.components.shared_components.MaterialInfo — DECLARES_METHOD → items.components.shared_components.MaterialInfo._make (Runtime class dictionary)
- items.components.shared_components.MaterialInfo — DECLARES_METHOD → items.components.shared_components.MaterialInfo._replace (Runtime class dictionary)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.armor (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.chanceToHitByExplosion (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.chanceToHitByProjectile (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.checkCaliberForHitAngleNorm (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.checkCaliberForRicochet (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.collideOnceOnly (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.continueTraceIfNoHit (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.damageKind (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.extra (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.kind (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.mayRicochet (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.multipleExtra (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.tags (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.useAntifragmentationLining (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.useArmorHomogenization (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.useHitAngle (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — DECLARES_PROPERTY → items.components.shared_components.MaterialInfo.vehicleDamageFactor (Runtime property descriptor)
- items.components.shared_components.MaterialInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.MechanicsParams — DECLARES_METHOD → items.components.shared_components.MechanicsParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.MechanicsParams — DECLARES_METHOD → items.components.shared_components.MechanicsParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.MechanicsParams — DECLARES_METHOD → items.components.shared_components.MechanicsParams._saveOrigin (Runtime class dictionary)
- items.components.shared_components.MechanicsParams — DECLARES_METHOD → items.components.shared_components.MechanicsParams.applyDynModifiersToMechanics (Runtime class dictionary)
- items.components.shared_components.MechanicsParams — DECLARES_METHOD → items.components.shared_components.MechanicsParams.applyMiscAttrToMechanics (Runtime class dictionary)
- items.components.shared_components.MechanicsParams — DECLARES_METHOD → items.components.shared_components.MechanicsParams.createMechanicsParamsOrigin (Runtime class dictionary)
- items.components.shared_components.MechanicsParams — DECLARES_METHOD → items.components.shared_components.MechanicsParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.MechanicsParams — DECLARES_METHOD → items.components.shared_components.MechanicsParams.getMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.MechanicsParams — DECLARES_METHOD → items.components.shared_components.MechanicsParams.getSubClasses (Runtime class dictionary)
- items.components.shared_components.MechanicsParams — DECLARES_METHOD → items.components.shared_components.MechanicsParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.MechanicsParams — DECLARES_METHOD → items.components.shared_components.MechanicsParams.readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.MechanicsParams — DECLARES_METHOD → items.components.shared_components.MechanicsParams.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.components.shared_components.MechanicsParams — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.MiscSlot — DECLARES_METHOD → items.components.shared_components.MiscSlot._asdict (Runtime class dictionary)
- items.components.shared_components.MiscSlot — DECLARES_METHOD → items.components.shared_components.MiscSlot._make (Runtime class dictionary)
- items.components.shared_components.MiscSlot — DECLARES_METHOD → items.components.shared_components.MiscSlot._replace (Runtime class dictionary)
- items.components.shared_components.MiscSlot — DECLARES_PROPERTY → items.components.shared_components.MiscSlot.attachNode (Runtime property descriptor)
- items.components.shared_components.MiscSlot — DECLARES_PROPERTY → items.components.shared_components.MiscSlot.position (Runtime property descriptor)
- items.components.shared_components.MiscSlot — DECLARES_PROPERTY → items.components.shared_components.MiscSlot.rotation (Runtime property descriptor)
- items.components.shared_components.MiscSlot — DECLARES_PROPERTY → items.components.shared_components.MiscSlot.slotId (Runtime property descriptor)
- items.components.shared_components.MiscSlot — DECLARES_PROPERTY → items.components.shared_components.MiscSlot.type (Runtime property descriptor)
- items.components.shared_components.MiscSlot — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.ModelStatesPaths — DECLARES_METHOD → items.components.shared_components.ModelStatesPaths.getPathByStateName (Runtime class dictionary)
- items.components.shared_components.ModelStatesPaths — DECLARES_PROPERTY → items.components.shared_components.ModelStatesPaths.destroyed (Runtime property descriptor)
- items.components.shared_components.ModelStatesPaths — DECLARES_PROPERTY → items.components.shared_components.ModelStatesPaths.exploded (Runtime property descriptor)
- items.components.shared_components.ModelStatesPaths — DECLARES_PROPERTY → items.components.shared_components.ModelStatesPaths.undamaged (Runtime property descriptor)
- items.components.shared_components.ModelStatesPaths — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.NodesAndGroups — DECLARES_METHOD → items.components.shared_components.NodesAndGroups._asdict (Runtime class dictionary)
- items.components.shared_components.NodesAndGroups — DECLARES_METHOD → items.components.shared_components.NodesAndGroups._make (Runtime class dictionary)
- items.components.shared_components.NodesAndGroups — DECLARES_METHOD → items.components.shared_components.NodesAndGroups._replace (Runtime class dictionary)
- items.components.shared_components.NodesAndGroups — DECLARES_PROPERTY → items.components.shared_components.NodesAndGroups.activePostmortem (Runtime property descriptor)
- items.components.shared_components.NodesAndGroups — DECLARES_PROPERTY → items.components.shared_components.NodesAndGroups.groups (Runtime property descriptor)
- items.components.shared_components.NodesAndGroups — DECLARES_PROPERTY → items.components.shared_components.NodesAndGroups.lodSettings (Runtime property descriptor)
- items.components.shared_components.NodesAndGroups — DECLARES_PROPERTY → items.components.shared_components.NodesAndGroups.nodes (Runtime property descriptor)
- items.components.shared_components.NodesAndGroups — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.ObjectSlot — DECLARES_METHOD → items.components.shared_components.ObjectSlot._asdict (Runtime class dictionary)
- items.components.shared_components.ObjectSlot — DECLARES_METHOD → items.components.shared_components.ObjectSlot._make (Runtime class dictionary)
- items.components.shared_components.ObjectSlot — DECLARES_METHOD → items.components.shared_components.ObjectSlot._replace (Runtime class dictionary)
- items.components.shared_components.ObjectSlot — DECLARES_PROPERTY → items.components.shared_components.ObjectSlot.name (Runtime property descriptor)
- items.components.shared_components.ObjectSlot — DECLARES_PROPERTY → items.components.shared_components.ObjectSlot.position (Runtime property descriptor)
- items.components.shared_components.ObjectSlot — DECLARES_PROPERTY → items.components.shared_components.ObjectSlot.rotation (Runtime property descriptor)
- items.components.shared_components.ObjectSlot — DECLARES_PROPERTY → items.components.shared_components.ObjectSlot.type (Runtime property descriptor)
- items.components.shared_components.ObjectSlot — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.OverheatGunParams — DECLARES_METHOD → items.components.shared_components.OverheatGunParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.OverheatGunParams — DECLARES_METHOD → items.components.shared_components.OverheatGunParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.OverheatGunParams — DECLARES_METHOD → items.components.shared_components.OverheatGunParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.OverheatGunParams — DECLARES_METHOD → items.components.shared_components.OverheatGunParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.OverheatGunParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.OverheatStacksParams — DECLARES_METHOD → items.components.shared_components.OverheatStacksParams._OverheatStacksParams__clampAimLevelBonus (Runtime class dictionary)
- items.components.shared_components.OverheatStacksParams — DECLARES_METHOD → items.components.shared_components.OverheatStacksParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.OverheatStacksParams — DECLARES_METHOD → items.components.shared_components.OverheatStacksParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.OverheatStacksParams — DECLARES_METHOD → items.components.shared_components.OverheatStacksParams.applyMiscAttrToMechanics (Runtime class dictionary)
- items.components.shared_components.OverheatStacksParams — DECLARES_METHOD → items.components.shared_components.OverheatStacksParams.configure (Runtime class dictionary)
- items.components.shared_components.OverheatStacksParams — DECLARES_METHOD → items.components.shared_components.OverheatStacksParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.OverheatStacksParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.PillboxSiegeModeParams — DECLARES_METHOD → items.components.shared_components.PillboxSiegeModeParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.PillboxSiegeModeParams — DECLARES_METHOD → items.components.shared_components.PillboxSiegeModeParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.PillboxSiegeModeParams — DECLARES_METHOD → items.components.shared_components.PillboxSiegeModeParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.PillboxSiegeModeParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.PowerModeParams — DECLARES_METHOD → items.components.shared_components.PowerModeParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.PowerModeParams — DECLARES_METHOD → items.components.shared_components.PowerModeParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.PowerModeParams — DECLARES_METHOD → items.components.shared_components.PowerModeParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.PowerModeParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.ProjectionDecalSlotDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.PropellantGunDamageFactors — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.PropellantGunParams — DECLARES_METHOD → items.components.shared_components.PropellantGunParams._PropellantGunParams__applyDamageFactor (Runtime class dictionary)
- items.components.shared_components.PropellantGunParams — DECLARES_METHOD → items.components.shared_components.PropellantGunParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.PropellantGunParams — DECLARES_METHOD → items.components.shared_components.PropellantGunParams._readChargeStages (Runtime class dictionary)
- items.components.shared_components.PropellantGunParams — DECLARES_METHOD → items.components.shared_components.PropellantGunParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.PropellantGunParams — DECLARES_METHOD → items.components.shared_components.PropellantGunParams.applyDynModifiersToMechanics (Runtime class dictionary)
- items.components.shared_components.PropellantGunParams — DECLARES_METHOD → items.components.shared_components.PropellantGunParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.PropellantGunParams — DECLARES_PROPERTY → items.components.shared_components.PropellantGunParams.maxCharge (Runtime property descriptor)
- items.components.shared_components.PropellantGunParams — DECLARES_PROPERTY → items.components.shared_components.PropellantGunParams.maxOvercharge (Runtime property descriptor)
- items.components.shared_components.PropellantGunParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.PropellantGunStage — DECLARES_METHOD → items.components.shared_components.PropellantGunStage._asdict (Runtime class dictionary)
- items.components.shared_components.PropellantGunStage — DECLARES_METHOD → items.components.shared_components.PropellantGunStage._make (Runtime class dictionary)
- items.components.shared_components.PropellantGunStage — DECLARES_METHOD → items.components.shared_components.PropellantGunStage._replace (Runtime class dictionary)
- items.components.shared_components.PropellantGunStage — DECLARES_PROPERTY → items.components.shared_components.PropellantGunStage.damageFactorLimits (Runtime property descriptor)
- items.components.shared_components.PropellantGunStage — DECLARES_PROPERTY → items.components.shared_components.PropellantGunStage.isOvercharge (Runtime property descriptor)
- items.components.shared_components.PropellantGunStage — DECLARES_PROPERTY → items.components.shared_components.PropellantGunStage.maxCharge (Runtime property descriptor)
- items.components.shared_components.PropellantGunStage — DECLARES_PROPERTY → items.components.shared_components.PropellantGunStage.modifiers (Runtime property descriptor)
- items.components.shared_components.PropellantGunStage — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.RechargeableNitroParams — DECLARES_METHOD → items.components.shared_components.RechargeableNitroParams._RechargeableNitroParams__applyMulModifier (Runtime class dictionary)
- items.components.shared_components.RechargeableNitroParams — DECLARES_METHOD → items.components.shared_components.RechargeableNitroParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.RechargeableNitroParams — DECLARES_METHOD → items.components.shared_components.RechargeableNitroParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.RechargeableNitroParams — DECLARES_METHOD → items.components.shared_components.RechargeableNitroParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.RechargeableNitroParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.RocketAccelerationParams — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.SIGHT_POINTER_COMMON_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.SecondaryGunParams — DECLARES_METHOD → items.components.shared_components.SecondaryGunParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.SecondaryGunParams — DECLARES_METHOD → items.components.shared_components.SecondaryGunParams._generateMechanicMiscAttributes (Runtime class dictionary)
- items.components.shared_components.SecondaryGunParams — DECLARES_METHOD → items.components.shared_components.SecondaryGunParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.SecondaryGunParams — DECLARES_METHOD → items.components.shared_components.SecondaryGunParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.SecondaryGunParams — DECLARES_METHOD → items.components.shared_components.SecondaryGunParams.getMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.SecondaryGunParams — DECLARES_METHOD → items.components.shared_components.SecondaryGunParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.SecondaryGunParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.ShellCalibrationBonus — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.ShellCalibrationParams — DECLARES_METHOD → items.components.shared_components.ShellCalibrationParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.ShellCalibrationParams — DECLARES_METHOD → items.components.shared_components.ShellCalibrationParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ShellCalibrationParams — DECLARES_METHOD → items.components.shared_components.ShellCalibrationParams.applyDynModifiersToMechanics (Runtime class dictionary)
- items.components.shared_components.ShellCalibrationParams — DECLARES_METHOD → items.components.shared_components.ShellCalibrationParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.ShellCalibrationParams — DECLARES_METHOD → items.components.shared_components.ShellCalibrationParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.ShellCalibrationParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.ShellSwitcherParams — DECLARES_METHOD → items.components.shared_components.ShellSwitcherParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.ShellSwitcherParams — DECLARES_METHOD → items.components.shared_components.ShellSwitcherParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.ShellSwitcherParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.SightPointerAbilityStage — DECLARES_METHOD → items.components.shared_components.SightPointerAbilityStage._asdict (Runtime class dictionary)
- items.components.shared_components.SightPointerAbilityStage — DECLARES_METHOD → items.components.shared_components.SightPointerAbilityStage._make (Runtime class dictionary)
- items.components.shared_components.SightPointerAbilityStage — DECLARES_METHOD → items.components.shared_components.SightPointerAbilityStage._replace (Runtime class dictionary)
- items.components.shared_components.SightPointerAbilityStage — DECLARES_PROPERTY → items.components.shared_components.SightPointerAbilityStage.angle (Runtime property descriptor)
- items.components.shared_components.SightPointerAbilityStage — DECLARES_PROPERTY → items.components.shared_components.SightPointerAbilityStage.duration (Runtime property descriptor)
- items.components.shared_components.SightPointerAbilityStage — DECLARES_PROPERTY → items.components.shared_components.SightPointerAbilityStage.id (Runtime property descriptor)
- items.components.shared_components.SightPointerAbilityStage — DECLARES_PROPERTY → items.components.shared_components.SightPointerAbilityStage.vehicleModifiers (Runtime property descriptor)
- items.components.shared_components.SightPointerAbilityStage — DECLARES_PROPERTY → items.components.shared_components.SightPointerAbilityStage.visionModifiers (Runtime property descriptor)
- items.components.shared_components.SightPointerAbilityStage — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.SightPointerParams — DECLARES_METHOD → items.components.shared_components.SightPointerParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.SightPointerParams — DECLARES_METHOD → items.components.shared_components.SightPointerParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.SightPointerParams — DECLARES_METHOD → items.components.shared_components.SightPointerParams._readStages (Runtime class dictionary)
- items.components.shared_components.SightPointerParams — DECLARES_METHOD → items.components.shared_components.SightPointerParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.SightPointerParams — DECLARES_PROPERTY → items.components.shared_components.SightPointerParams.duration (Runtime property descriptor)
- items.components.shared_components.SightPointerParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.components.shared_components.SpecBoostModeParams — DECLARES_METHOD → items.components.shared_components.SpecBoostModeParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.SpecBoostModeParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.SpeedTriggerData — DECLARES_METHOD → items.components.shared_components.SpeedTriggerData._asdict (Runtime class dictionary)
- items.components.shared_components.SpeedTriggerData — DECLARES_METHOD → items.components.shared_components.SpeedTriggerData._make (Runtime class dictionary)
- items.components.shared_components.SpeedTriggerData — DECLARES_METHOD → items.components.shared_components.SpeedTriggerData._replace (Runtime class dictionary)
- items.components.shared_components.SpeedTriggerData — DECLARES_PROPERTY → items.components.shared_components.SpeedTriggerData.enableSpeed (Runtime property descriptor)
- items.components.shared_components.SpeedTriggerData — DECLARES_PROPERTY → items.components.shared_components.SpeedTriggerData.hysteresisSpeed (Runtime property descriptor)
- items.components.shared_components.SpeedTriggerData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.StagedJetBoostersParams — DECLARES_METHOD → items.components.shared_components.StagedJetBoostersParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.StagedJetBoostersParams — DECLARES_METHOD → items.components.shared_components.StagedJetBoostersParams._readCustomRotationPoints (Runtime class dictionary)
- items.components.shared_components.StagedJetBoostersParams — DECLARES_METHOD → items.components.shared_components.StagedJetBoostersParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.StagedJetBoostersParams — DECLARES_METHOD → items.components.shared_components.StagedJetBoostersParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.StagedJetBoostersParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.StanceDanceParams — DECLARES_METHOD → items.components.shared_components.StanceDanceParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.StanceDanceParams — DECLARES_METHOD → items.components.shared_components.StanceDanceParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.StanceDanceParams — DECLARES_METHOD → items.components.shared_components.StanceDanceParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.StanceDanceParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.StationaryReloadParams — DECLARES_METHOD → items.components.shared_components.StationaryReloadParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.StationaryReloadParams — DECLARES_METHOD → items.components.shared_components.StationaryReloadParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.StationaryReloadParams — DECLARES_METHOD → items.components.shared_components.StationaryReloadParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.StationaryReloadParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.SupportWeaponParams — DECLARES_METHOD → items.components.shared_components.SupportWeaponParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.SupportWeaponParams — DECLARES_METHOD → items.components.shared_components.SupportWeaponParams.isActiveMechanics (Runtime class dictionary)
- items.components.shared_components.SupportWeaponParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.SwingingSettings — DECLARES_METHOD → items.components.shared_components.SwingingSettings._asdict (Runtime class dictionary)
- items.components.shared_components.SwingingSettings — DECLARES_METHOD → items.components.shared_components.SwingingSettings._make (Runtime class dictionary)
- items.components.shared_components.SwingingSettings — DECLARES_METHOD → items.components.shared_components.SwingingSettings._replace (Runtime class dictionary)
- items.components.shared_components.SwingingSettings — DECLARES_PROPERTY → items.components.shared_components.SwingingSettings.lodDist (Runtime property descriptor)
- items.components.shared_components.SwingingSettings — DECLARES_PROPERTY → items.components.shared_components.SwingingSettings.pitchParams (Runtime property descriptor)
- items.components.shared_components.SwingingSettings — DECLARES_PROPERTY → items.components.shared_components.SwingingSettings.rollParams (Runtime property descriptor)
- items.components.shared_components.SwingingSettings — DECLARES_PROPERTY → items.components.shared_components.SwingingSettings.sensitivityToImpulse (Runtime property descriptor)
- items.components.shared_components.SwingingSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.TargetDesignatorParams — DECLARES_METHOD → items.components.shared_components.TargetDesignatorParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.TargetDesignatorParams — DECLARES_METHOD → items.components.shared_components.TargetDesignatorParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.TargetDesignatorParams — DECLARES_METHOD → items.components.shared_components.TargetDesignatorParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.TargetDesignatorParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components.TemperatureGunParams — DECLARES_METHOD → items.components.shared_components.TemperatureGunParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.TemperatureGunParams — DECLARES_METHOD → items.components.shared_components.TemperatureGunParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.TemperatureGunParams — DECLARES_METHOD → items.components.shared_components.TemperatureGunParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.TemperatureGunParams — DECLARES_PROPERTY → items.components.shared_components.TemperatureGunParams.maxTemperature (Runtime property descriptor)
- items.components.shared_components.TemperatureGunParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.components.shared_components.TemperatureGunThermalStates — DECLARES_METHOD → items.components.shared_components.TemperatureGunThermalStates.readThermalStates (Runtime class dictionary)
- items.components.shared_components.TemperatureGunThermalStates — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.TemperatureGunThermalState — DECLARES_METHOD → items.components.shared_components.TemperatureGunThermalState._asdict (Runtime class dictionary)
- items.components.shared_components.TemperatureGunThermalState — DECLARES_METHOD → items.components.shared_components.TemperatureGunThermalState._make (Runtime class dictionary)
- items.components.shared_components.TemperatureGunThermalState — DECLARES_METHOD → items.components.shared_components.TemperatureGunThermalState._replace (Runtime class dictionary)
- items.components.shared_components.TemperatureGunThermalState — DECLARES_PROPERTY → items.components.shared_components.TemperatureGunThermalState.modifiers (Runtime property descriptor)
- items.components.shared_components.TemperatureGunThermalState — DECLARES_PROPERTY → items.components.shared_components.TemperatureGunThermalState.temperature (Runtime property descriptor)
- items.components.shared_components.TemperatureGunThermalState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.TickedImpulseData — DECLARES_METHOD → items.components.shared_components.TickedImpulseData._asdict (Runtime class dictionary)
- items.components.shared_components.TickedImpulseData — DECLARES_METHOD → items.components.shared_components.TickedImpulseData._make (Runtime class dictionary)
- items.components.shared_components.TickedImpulseData — DECLARES_METHOD → items.components.shared_components.TickedImpulseData._replace (Runtime class dictionary)
- items.components.shared_components.TickedImpulseData — DECLARES_PROPERTY → items.components.shared_components.TickedImpulseData.applyPoint (Runtime property descriptor)
- items.components.shared_components.TickedImpulseData — DECLARES_PROPERTY → items.components.shared_components.TickedImpulseData.cooldown (Runtime property descriptor)
- items.components.shared_components.TickedImpulseData — DECLARES_PROPERTY → items.components.shared_components.TickedImpulseData.magnitudePerTick (Runtime property descriptor)
- items.components.shared_components.TickedImpulseData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.shared_components.VehicleMechanic — DECLARES_METHOD → items.components.shared_components.VehicleMechanic.find (Runtime class dictionary)
- items.components.shared_components.VehicleMechanic — INHERITS → enum.Enum (Runtime class __bases__)
- items.components.shared_components.WheeledDashParams — DECLARES_METHOD → items.components.shared_components.WheeledDashParams._applyMechanicsAttrs (Runtime class dictionary)
- items.components.shared_components.WheeledDashParams — DECLARES_METHOD → items.components.shared_components.WheeledDashParams._readMechanicsParams (Runtime class dictionary)
- items.components.shared_components.WheeledDashParams — DECLARES_METHOD → items.components.shared_components.WheeledDashParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.components.shared_components.WheeledDashParams — DECLARES_METHOD → items.components.shared_components.WheeledDashParams.readReloadTimeBoostData (Runtime class dictionary)
- items.components.shared_components.WheeledDashParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- items.components.shared_components._I18nConvertedFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shared_components — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- items.components.shared_components — EXPOSES_RUNTIME_INSTANCE → items.components.shared_components.Camouflage (Instance found in module global namespace)
- items.components.shared_components — EXPOSES_RUNTIME_INSTANCE → items.components.shared_components.MaterialInfo (Instance found in module global namespace)
- items.components.shared_components — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- items.components.shared_components — IMPORTS → helpers.i18n (Runtime module namespace reference)
- items.components.shared_components — IMPORTS → items._xml (Runtime module namespace reference)
- items.components.shared_components — IMPORTS → items.components.c11n_constants (Runtime module namespace reference)
- items.components.shared_components — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.components.shared_components — IMPORTS → items.components.path_builder (Runtime module namespace reference)
- items.components.shared_components — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:09Z | runtime_introspection | Read-only REPL inventory: 352 symbols and 338 relationships.
