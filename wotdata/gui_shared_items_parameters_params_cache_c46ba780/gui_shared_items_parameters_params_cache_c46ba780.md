# gui.shared.items_parameters.params_cache runtime API

- Module: gui.shared.items_parameters.params_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:20Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### gui.shared.items_parameters.params_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ACTION_TYPES", 
    "BonusTypes", 
    "CHASSIS_MECHANIC_DETECTORS", 
    "ENGINE_MECHANICS_BITS", 
    "ENGINE_MECHANIC_DETECTORS", 
    "EQUIPMENT_TYPES", 
    "GUN_MECHANICS_TO_RELOAD_TYPES", 
    "GUN_MECHANIC_DETECTORS", 
    "GUN_NORMAL", 
    "ITEM_TYPES", 
    "ParamsCacheData", 
    "PrecachedEquipment", 
    "PrecachedGun", 
    "PrecachedOptionalDevice", 
    "PrecachedShell", 
    "SoftException", 
    "VehicleDescrsCache", 
    "VehicleMechanicKeys", 
    "_ParamsCache", 
    "_getVehicleSuitablesByType", 
    "_getVehiclesWithoutCamouflage", 
    "_precacheChassis", 
    "_precacheEngines", 
    "_precacheEquipments", 
    "_precacheGuns", 
    "_precacheOptionalDevices", 
    "_precacheShells", 
    "_readCache", 
    "absolute_import", 
    "calcGunParams", 
    "calcShellParams", 
    "debugTime", 
    "defaultdict", 
    "g_paramsCache", 
    "getEquipmentParameters", 
    "getVehicleType", 
    "hasChassisMechanicBit", 
    "iteritems", 
    "itertools", 
    "itervalues", 
    "math", 
    "namedtuple", 
    "nations", 
    "partial", 
    "pdc", 
    "sys", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "xml_reader"
  ]
}

### gui.shared.items_parameters.params_cache.ACTION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

### gui.shared.items_parameters.params_cache.BonusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.shared.items_parameters.params_cache.EQUIPMENT_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

### gui.shared.items_parameters.params_cache.GUN_MECHANICS_TO_RELOAD_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

### gui.shared.items_parameters.params_cache.GUN_NORMAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params_cache.ITEM_TYPES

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

### gui.shared.items_parameters.params_cache.ParamsCacheData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ParamsCacheData(cache, wheeledChassisParams, noCamouflageVehicles, vehiclesCache)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cache", 
    "noCamouflageVehicles", 
    "vehiclesCache", 
    "wheeledChassisParams"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.items_parameters.params_cache.ParamsCacheData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData", 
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

### gui.shared.items_parameters.params_cache.ParamsCacheData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ParamsCacheData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData", 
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

### gui.shared.items_parameters.params_cache.ParamsCacheData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ParamsCacheData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData", 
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

### gui.shared.items_parameters.params_cache.ParamsCacheData.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData"
}

### gui.shared.items_parameters.params_cache.ParamsCacheData.noCamouflageVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData"
}

### gui.shared.items_parameters.params_cache.ParamsCacheData.vehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData"
}

### gui.shared.items_parameters.params_cache.ParamsCacheData.wheeledChassisParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData"
}

### gui.shared.items_parameters.params_cache.PrecachedEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PrecachedEquipment(nations, params)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "nations", 
    "params"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.items_parameters.params_cache.PrecachedEquipment._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedEquipment", 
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

### gui.shared.items_parameters.params_cache.PrecachedEquipment._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PrecachedEquipment object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedEquipment", 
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

### gui.shared.items_parameters.params_cache.PrecachedEquipment._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PrecachedEquipment object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedEquipment", 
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

### gui.shared.items_parameters.params_cache.PrecachedEquipment.nations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedEquipment"
}

### gui.shared.items_parameters.params_cache.PrecachedEquipment.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedEquipment"
}

### gui.shared.items_parameters.params_cache.PrecachedGun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clipVehicles", 
    "clipVehiclesNames", 
    "getReloadingType", 
    "getTurretsForVehicle", 
    "hasMechanic", 
    "hasMechanicForVehicle"
  ], 
  "bases": [
    "gui.shared.items_parameters.params_cache.PrecachedGun"
  ]
}

### gui.shared.items_parameters.params_cache.PrecachedGun.clipVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedGun"
}

### gui.shared.items_parameters.params_cache.PrecachedGun.clipVehiclesNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedGun"
}

### gui.shared.items_parameters.params_cache.PrecachedGun.getReloadingType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.PrecachedGun.getTurretsForVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.PrecachedGun.hasMechanic

- Kind: method
- Signature: (self, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.PrecachedGun.hasMechanicForVehicle

- Kind: method
- Signature: (self, mechanic, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedGun", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.PrecachedOptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PrecachedOptionalDevice(weight, nations)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "nations", 
    "weight"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.items_parameters.params_cache.PrecachedOptionalDevice._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedOptionalDevice", 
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

### gui.shared.items_parameters.params_cache.PrecachedOptionalDevice._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PrecachedOptionalDevice object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedOptionalDevice", 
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

### gui.shared.items_parameters.params_cache.PrecachedOptionalDevice._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PrecachedOptionalDevice object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedOptionalDevice", 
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

### gui.shared.items_parameters.params_cache.PrecachedOptionalDevice.nations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedOptionalDevice"
}

### gui.shared.items_parameters.params_cache.PrecachedOptionalDevice.weight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedOptionalDevice"
}

### gui.shared.items_parameters.params_cache.PrecachedShell

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PrecachedShell(guns, params)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "guns", 
    "params"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.items_parameters.params_cache.PrecachedShell._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedShell", 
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

### gui.shared.items_parameters.params_cache.PrecachedShell._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PrecachedShell object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedShell", 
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

### gui.shared.items_parameters.params_cache.PrecachedShell._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PrecachedShell object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedShell", 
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

### gui.shared.items_parameters.params_cache.PrecachedShell.guns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedShell"
}

### gui.shared.items_parameters.params_cache.PrecachedShell.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedShell"
}

### gui.shared.items_parameters.params_cache.SoftException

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

### gui.shared.items_parameters.params_cache.VehicleDescrsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_local", 
    "clear", 
    "generator", 
    "load"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params_cache.VehicleDescrsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.VehicleDescrsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.VehicleDescrsCache.generator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.VehicleDescrsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16483, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.VehicleDescrsCache.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache.VehicleDescrsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.VehicleMechanicKeys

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

### gui.shared.items_parameters.params_cache._ParamsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ParamsCache__bonuses", 
    "_ParamsCache__cache", 
    "_ParamsCache__noCamouflageVehicles", 
    "_ParamsCache__simplifiedParamsCoefficients", 
    "_ParamsCache__wheeledChassisParams", 
    "getBonuses", 
    "getCompatibleArtefacts", 
    "getComponentVehiclesNames", 
    "getGunReloadingSystemType", 
    "getPrecachedParameters", 
    "getSimplifiedCoefficients", 
    "getVehiclesWithoutCamouflage", 
    "getWheeledChassisAxleLockAngles", 
    "hasChassisMechanic", 
    "hasEngineMechanic", 
    "hasGunMechanic", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params_cache._ParamsCache.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._ParamsCache.getCompatibleArtefacts

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._ParamsCache.getComponentVehiclesNames

- Kind: method
- Signature: (self, typeCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._ParamsCache.getGunReloadingSystemType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemCD", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._ParamsCache.getPrecachedParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeCompactDescr", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._ParamsCache.getSimplifiedCoefficients

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._ParamsCache.getVehiclesWithoutCamouflage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._ParamsCache.getWheeledChassisAxleLockAngles

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._ParamsCache.hasChassisMechanic

- Kind: method
- Signature: (self, itemCD, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemCD", 
      "mechanic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._ParamsCache.hasEngineMechanic

- Kind: method
- Signature: (self, itemCD, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemCD", 
      "mechanic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._ParamsCache.hasGunMechanic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemCD", 
      "mechanic", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._ParamsCache.init

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.items_parameters.params_cache._getVehicleSuitablesByType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicleType", 
      "itemTypeId", 
      "turretPID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._getVehiclesWithoutCamouflage

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._precacheChassis

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._precacheEngines

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._precacheEquipments

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._precacheGuns

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._precacheOptionalDevices

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._precacheShells

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache._readCache

- Kind: function
- Signature: (vehiclesCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesCache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_cache.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.calcGunParams

- Kind: function
- Signature: (gunDescr, descriptors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gunDescr", 
      "descriptors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.calcShellParams

- Kind: function
- Signature: (descriptors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "descriptors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.debugTime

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
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.defaultdict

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

### gui.shared.items_parameters.params_cache.getEquipmentParameters

- Kind: function
- Signature: (eqpDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eqpDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.getVehicleType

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

### gui.shared.items_parameters.params_cache.hasChassisMechanicBit

- Kind: function
- Signature: (mask, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mask", 
      "mechanic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/mechanic_detectors.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_cache.iteritems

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

### gui.shared.items_parameters.params_cache.itervalues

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
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.items_parameters.params_cache.namedtuple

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

### gui.shared.items_parameters.params_cache.partial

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

### gui.shared.items_parameters.params_cache.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.items_parameters.params_cache.BonusTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.ParamsCacheData — DECLARES_METHOD → gui.shared.items_parameters.params_cache.ParamsCacheData._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.ParamsCacheData — DECLARES_METHOD → gui.shared.items_parameters.params_cache.ParamsCacheData._make (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.ParamsCacheData — DECLARES_METHOD → gui.shared.items_parameters.params_cache.ParamsCacheData._replace (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.ParamsCacheData — DECLARES_PROPERTY → gui.shared.items_parameters.params_cache.ParamsCacheData.cache (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.ParamsCacheData — DECLARES_PROPERTY → gui.shared.items_parameters.params_cache.ParamsCacheData.noCamouflageVehicles (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.ParamsCacheData — DECLARES_PROPERTY → gui.shared.items_parameters.params_cache.ParamsCacheData.vehiclesCache (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.ParamsCacheData — DECLARES_PROPERTY → gui.shared.items_parameters.params_cache.ParamsCacheData.wheeledChassisParams (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.ParamsCacheData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.PrecachedEquipment — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedEquipment._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedEquipment — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedEquipment._make (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedEquipment — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedEquipment._replace (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedEquipment — DECLARES_PROPERTY → gui.shared.items_parameters.params_cache.PrecachedEquipment.nations (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedEquipment — DECLARES_PROPERTY → gui.shared.items_parameters.params_cache.PrecachedEquipment.params (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedEquipment — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.PrecachedGun — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedGun.getReloadingType (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedGun — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedGun.getTurretsForVehicle (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedGun — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedGun.hasMechanic (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedGun — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedGun.hasMechanicForVehicle (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedGun — DECLARES_PROPERTY → gui.shared.items_parameters.params_cache.PrecachedGun.clipVehicles (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedGun — DECLARES_PROPERTY → gui.shared.items_parameters.params_cache.PrecachedGun.clipVehiclesNames (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedGun — INHERITS → gui.shared.items_parameters.params_cache.PrecachedGun (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.PrecachedOptionalDevice — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedOptionalDevice._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedOptionalDevice — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedOptionalDevice._make (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedOptionalDevice — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedOptionalDevice._replace (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedOptionalDevice — DECLARES_PROPERTY → gui.shared.items_parameters.params_cache.PrecachedOptionalDevice.nations (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedOptionalDevice — DECLARES_PROPERTY → gui.shared.items_parameters.params_cache.PrecachedOptionalDevice.weight (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedOptionalDevice — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.PrecachedShell — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedShell._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedShell — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedShell._make (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedShell — DECLARES_METHOD → gui.shared.items_parameters.params_cache.PrecachedShell._replace (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedShell — DECLARES_PROPERTY → gui.shared.items_parameters.params_cache.PrecachedShell.guns (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedShell — DECLARES_PROPERTY → gui.shared.items_parameters.params_cache.PrecachedShell.params (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedShell — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.VehicleDescrsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache.VehicleDescrsCache.clear (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.VehicleDescrsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache.VehicleDescrsCache.generator (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.VehicleDescrsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache.VehicleDescrsCache.load (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.VehicleDescrsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_cache._ParamsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache._ParamsCache.getBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache._ParamsCache.getCompatibleArtefacts (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache._ParamsCache.getComponentVehiclesNames (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache._ParamsCache.getGunReloadingSystemType (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache._ParamsCache.getPrecachedParameters (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache._ParamsCache.getSimplifiedCoefficients (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache._ParamsCache.getVehiclesWithoutCamouflage (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache._ParamsCache.getWheeledChassisAxleLockAngles (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache._ParamsCache.hasChassisMechanic (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache._ParamsCache.hasEngineMechanic (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache._ParamsCache.hasGunMechanic (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache — DECLARES_METHOD → gui.shared.items_parameters.params_cache._ParamsCache.init (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_cache — EXPOSES_RUNTIME_INSTANCE → BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.shared.items_parameters.params_cache — EXPOSES_RUNTIME_INSTANCE → items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.shared.items_parameters.params_cache — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.items_parameters.params_cache — IMPORTS → gui.shared.items_parameters.xml_reader (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache — IMPORTS → itertools (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache — IMPORTS → math (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache — IMPORTS → nations (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache — IMPORTS → persistent_data_cache_common (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache — IMPORTS → sys (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:20Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 66 relationships.
