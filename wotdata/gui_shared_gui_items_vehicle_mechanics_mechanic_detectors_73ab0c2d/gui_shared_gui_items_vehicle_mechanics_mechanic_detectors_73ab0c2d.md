# gui.shared.gui_items.vehicle_mechanics.mechanic_detectors runtime API

- Module: gui.shared.gui_items.vehicle_mechanics.mechanic_detectors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:05Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "CHASSIS_MECHANICS_BITS", 
    "CHASSIS_MECHANIC_DETECTORS", 
    "ChassisTypes", 
    "ENGINE_MECHANICS_BITS", 
    "ENGINE_MECHANIC_DETECTORS", 
    "GUN_AUTO_RELOAD", 
    "GUN_AUTO_SHOOT", 
    "GUN_CAN_BE_AUTO_RELOAD", 
    "GUN_CAN_BE_AUTO_SHOOT", 
    "GUN_CAN_BE_CLIP", 
    "GUN_CAN_BE_DUAL_GUN", 
    "GUN_CAN_BE_LOW_CHARGE_SHOT", 
    "GUN_CAN_BE_TWIN_GUN", 
    "GUN_CLIP", 
    "GUN_DUAL_GUN", 
    "GUN_MECHANICS_TO_RELOAD_TYPES", 
    "GUN_MECHANIC_DETECTORS", 
    "GUN_TWIN_GUN", 
    "LOW_CHARGE_SHOT", 
    "ModuleMechanicData", 
    "OrderedDict", 
    "SpecBoostModeMechanicVariant", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "getMechanicFromMechanicsParams", 
    "hasChassisMechanicBit", 
    "isAutoReloadGun", 
    "isAutoShootGun", 
    "isCombatThrottleEngine", 
    "isDualAccuracy", 
    "isDualGun", 
    "isHydraulicChassis", 
    "isLowChargeShotGun", 
    "isTwinGun", 
    "namedtuple", 
    "typing", 
    "viewitems"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ChassisTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AUTO_SIEGE", 
    "DEFAULT", 
    "ON_SPOT_ROTATION_WHEELED", 
    "WHEELED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_AUTO_RELOAD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_AUTO_SHOOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CAN_BE_AUTO_RELOAD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CAN_BE_AUTO_SHOOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CAN_BE_CLIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CAN_BE_DUAL_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CAN_BE_LOW_CHARGE_SHOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CAN_BE_TWIN_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CLIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_DUAL_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_MECHANICS_TO_RELOAD_TYPES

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

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_TWIN_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.LOW_CHARGE_SHOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ModuleMechanicData(mask, getter)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "getter", 
    "mask"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData", 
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

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModuleMechanicData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData", 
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

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModuleMechanicData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData", 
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

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData.getter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData.mask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData"
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.SpecBoostModeMechanicVariant

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMBAT_THROTTLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicVariant", 
    "enum.Enum"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.VehicleMechanicKeys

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

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.getMechanicFromMechanicsParams

- Kind: function
- Signature: (mechanicParams, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mechanicParams", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.hasChassisMechanicBit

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

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isAutoReloadGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gun"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isAutoShootGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gun"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isCombatThrottleEngine

- Kind: function
- Signature: (vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/mechanic_detectors.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isDualAccuracy

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gun"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isDualGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gun"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isHydraulicChassis

- Kind: function
- Signature: (vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/mechanic_detectors.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isLowChargeShotGun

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
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isTwinGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gun"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.namedtuple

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

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.viewitems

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

- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ChassisTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData._asdict (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData._make (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData._replace (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData.getter (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData.mask (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.clear (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.copy (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.fromkeys (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.items (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.iteritems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.iterkeys (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.itervalues (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.keys (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.move_to_end (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.pop (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.popitem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.setdefault (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.update (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.values (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.SpecBoostModeMechanicVariant — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.SpecBoostModeMechanicVariant — INHERITS → items.vehicle_mechanics_types.VehicleMechanicVariant (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors — EXPOSES_RUNTIME_INSTANCE → BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:05Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 28 relationships.
