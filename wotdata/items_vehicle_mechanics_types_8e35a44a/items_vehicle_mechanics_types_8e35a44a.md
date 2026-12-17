# items.vehicle_mechanics_types runtime API

- Module: items.vehicle_mechanics_types
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:42Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### items.vehicle_mechanics_types

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL_VEHICLE_MECHANIC_KEYS", 
    "Enum", 
    "MECHANIC_KEY_BY_NAME", 
    "SpecBoostModeMechanicVariant", 
    "VEHICLE_MECHANIC_VALUES", 
    "VehicleMechanic", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "VehicleMechanicVariant", 
    "_MECHANIC_VARIANT_TYPES_BY_MECHANIC", 
    "_MECHANIC_VARIANT_VALUES_BY_MECHANIC", 
    "_xml", 
    "absolute_import", 
    "getVehicleMechanicKey", 
    "readMechanicVariant", 
    "typing", 
    "viewitems"
  ]
}

### items.vehicle_mechanics_types.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicle_mechanics_types.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_mechanics_types.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_mechanics_types.SpecBoostModeMechanicVariant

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

### items.vehicle_mechanics_types.VehicleMechanic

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

### items.vehicle_mechanics_types.VehicleMechanic.find

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_mechanics_types.VehicleMechanic", 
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

### items.vehicle_mechanics_types.VehicleMechanicKey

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

### items.vehicle_mechanics_types.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_mechanics_types.VehicleMechanicKey"
}

### items.vehicle_mechanics_types.VehicleMechanicKeys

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

### items.vehicle_mechanics_types.VehicleMechanicVariant

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fromString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.vehicle_mechanics_types.VehicleMechanicVariant.fromString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.vehicle_mechanics_types.VehicleMechanicVariant", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_mechanics_types.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_mechanics_types.getVehicleMechanicKey

- Kind: function
- Signature: (mechanic, mechanicParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mechanic", 
      "mechanicParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_mechanics_types.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.vehicle_mechanics_types.readMechanicVariant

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

### items.vehicle_mechanics_types.viewitems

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

- items.vehicle_mechanics_types.Enum — DECLARES_METHOD → items.vehicle_mechanics_types.Enum._convert (Runtime class dictionary)
- items.vehicle_mechanics_types.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicle_mechanics_types.SpecBoostModeMechanicVariant — INHERITS → enum.Enum (Runtime class __bases__)
- items.vehicle_mechanics_types.SpecBoostModeMechanicVariant — INHERITS → items.vehicle_mechanics_types.VehicleMechanicVariant (Runtime class __bases__)
- items.vehicle_mechanics_types.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicle_mechanics_types.VehicleMechanicKey — DECLARES_PROPERTY → items.vehicle_mechanics_types.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- items.vehicle_mechanics_types.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- items.vehicle_mechanics_types.VehicleMechanicVariant — DECLARES_METHOD → items.vehicle_mechanics_types.VehicleMechanicVariant.fromString (Runtime class dictionary)
- items.vehicle_mechanics_types.VehicleMechanicVariant — INHERITS → __builtin__.object (Runtime class __bases__)
- items.vehicle_mechanics_types.VehicleMechanic — DECLARES_METHOD → items.vehicle_mechanics_types.VehicleMechanic.find (Runtime class dictionary)
- items.vehicle_mechanics_types.VehicleMechanic — INHERITS → enum.Enum (Runtime class __bases__)
- items.vehicle_mechanics_types — IMPORTS → items._xml (Runtime module namespace reference)
- items.vehicle_mechanics_types — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:42Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
