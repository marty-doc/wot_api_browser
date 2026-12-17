# gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:36:26Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ChassisComparator", 
    "EngineComparator", 
    "GUI_ITEM_TYPE", 
    "GunComparator", 
    "GunParams", 
    "IItemsCache", 
    "REQ_CRITERIA", 
    "RadioComparator", 
    "TopModulesChecker", 
    "TurretComparator", 
    "_BaseModuleComparator", 
    "_COMMON_CRITERIA", 
    "absolute_import", 
    "dependency", 
    "operator"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.ChassisComparator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mostValuableParam"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.ChassisComparator.mostValuableParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.ChassisComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "excludes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.EngineComparator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mostValuableParam"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.EngineComparator.mostValuableParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.EngineComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "excludes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunComparator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_GunComparator__vehicle", 
    "mostValuableParam"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunComparator.mostValuableParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "excludes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_GUNS_WITH_HIDDEN_RELOAD_TIME", 
    "_GunParams__getVehicleGun", 
    "_GunParams__isSiegeModeDescr", 
    "_extractRawParams", 
    "_getCompatible", 
    "aimingTime", 
    "autoReloadTime", 
    "avgDamageList", 
    "avgDamagePerMinute", 
    "avgPiercingPower", 
    "burstCount", 
    "burstSize", 
    "burstTimeInterval", 
    "caliber", 
    "chargeTime", 
    "clipVehiclesCD", 
    "clipVehiclesCompatibles", 
    "compatibles", 
    "continuousDamagePerSecond", 
    "continuousShotsPerMinute", 
    "dispertionRadius", 
    "dualAccuracyAfterShotDispersionAngle", 
    "dualAccuracyCoolingDelay", 
    "getParamsDict", 
    "getReloadingType", 
    "maxAvgMutableDamageList", 
    "maxShotDistance", 
    "minAvgMutableDamageList", 
    "rateTime", 
    "reloadMagazineTime", 
    "reloadTime", 
    "reloadTimeSecs", 
    "reloadTimeSingleGun", 
    "reloadTimeTwinGun", 
    "shellLoadingTime", 
    "shellReloadingTime", 
    "shellsCompatibles", 
    "shellsCount", 
    "stunMaxDurationList", 
    "stunMinDurationList"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams._GunParams__getVehicleGun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams._GunParams__isSiegeModeDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams._extractRawParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams._getCompatible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.aimingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.autoReloadTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.avgDamageList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.avgDamagePerMinute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.avgPiercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.burstCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.burstSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.burstTimeInterval

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.caliber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.chargeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.clipVehiclesCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.clipVehiclesCompatibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.compatibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.continuousDamagePerSecond

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.continuousShotsPerMinute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.dispertionRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.dualAccuracyAfterShotDispersionAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.dualAccuracyCoolingDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.getParamsDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.getReloadingType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.maxAvgMutableDamageList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.maxShotDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.minAvgMutableDamageList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.rateTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.reloadMagazineTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.reloadTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.reloadTimeSecs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.reloadTimeSingleGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.reloadTimeTwinGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.shellLoadingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.shellReloadingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.shellsCompatibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.shellsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.stunMaxDurationList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.stunMinDurationList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.RadioComparator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mostValuableParam"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.RadioComparator.mostValuableParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.RadioComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "excludes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TopModulesChecker__check", 
    "_TopModulesChecker__vehicle", 
    "_comparators", 
    "_requestCriteria", 
    "clear", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker._TopModulesChecker__check

- Kind: method
- Signature: (self, functor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "functor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker.process

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TurretComparator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mostValuableParam"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TurretComparator.mostValuableParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TurretComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "excludes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getModuleParam", 
    "_getValuableParam", 
    "_items", 
    "_vehicle", 
    "clear", 
    "itemsCache", 
    "maxCreditsCost", 
    "maxLvl", 
    "mostValuableParam"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator._getModuleParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "getter", 
      "excludes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator._getValuableParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "excludes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator.maxCreditsCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "excludes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator.maxLvl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "excludes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator.mostValuableParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "excludes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_top_modules.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._COMMON_CRITERIA

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_protector", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_conditions", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.ChassisComparator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.ChassisComparator.mostValuableParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.ChassisComparator — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.EngineComparator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.EngineComparator.mostValuableParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.EngineComparator — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunComparator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunComparator.mostValuableParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunComparator — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams._GunParams__getVehicleGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams._GunParams__isSiegeModeDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams._extractRawParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams._getCompatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.getParamsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.getReloadingType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.aimingTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.autoReloadTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.avgDamageList (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.avgDamagePerMinute (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.avgPiercingPower (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.burstCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.burstSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.burstTimeInterval (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.caliber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.chargeTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.clipVehiclesCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.clipVehiclesCompatibles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.compatibles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.continuousDamagePerSecond (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.continuousShotsPerMinute (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.dispertionRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.dualAccuracyAfterShotDispersionAngle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.dualAccuracyCoolingDelay (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.maxAvgMutableDamageList (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.maxShotDistance (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.minAvgMutableDamageList (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.rateTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.reloadMagazineTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.reloadTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.reloadTimeSecs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.reloadTimeSingleGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.reloadTimeTwinGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.shellLoadingTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.shellReloadingTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.shellsCompatibles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.shellsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.stunMaxDurationList (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams.stunMinDurationList (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.GunParams — INHERITS → gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.RadioComparator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.RadioComparator.mostValuableParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.RadioComparator — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker._TopModulesChecker__check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker.process (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TopModulesChecker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TurretComparator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TurretComparator.mostValuableParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules.TurretComparator — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator._getModuleParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator._getValuableParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator.maxCreditsCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator.maxLvl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator.mostValuableParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules._BaseModuleComparator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules — EXPOSES_RUNTIME_INSTANCE → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_top_modules — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:36:26Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 81 relationships.
