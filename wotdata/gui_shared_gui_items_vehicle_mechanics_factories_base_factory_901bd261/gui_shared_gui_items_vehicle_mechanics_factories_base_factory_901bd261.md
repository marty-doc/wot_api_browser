# gui.shared.gui_items.vehicle_mechanics.factories.base_factory runtime API

- Module: gui.shared.gui_items.vehicle_mechanics.factories.base_factory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:00Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseMechanicFactory", 
    "GUI_ITEM_TYPE", 
    "IMechanicFactory", 
    "MECHANIC_OVERRIDES", 
    "VEHICLE_MECHANIC_VALUES", 
    "VehicleMechanic", 
    "absolute_import", 
    "chain", 
    "getVehicleMechanicKey", 
    "typing", 
    "viewitems"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMechanicsChecks", 
    "_getMechanicsParams", 
    "getMechanics"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/base_factory.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory._getMechanicsParams

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/base_factory.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr", 
      "mechanics", 
      "withOverrides"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/base_factory.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory.GUI_ITEM_TYPE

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

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory.IMechanicFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMechanics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory.IMechanicFactory.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.IMechanicFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr", 
      "mechanics", 
      "withOverrides"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory.VehicleMechanic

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

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory.VehicleMechanic.find

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.VehicleMechanic", 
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

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory.getVehicleMechanicKey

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

### gui.shared.gui_items.vehicle_mechanics.factories.base_factory.viewitems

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

- gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory._getMechanicsParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.base_factory.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.base_factory.IMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.IMechanicFactory.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.base_factory.IMechanicFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.base_factory.VehicleMechanic — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.VehicleMechanic.find (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.base_factory.VehicleMechanic — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.base_factory.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.base_factory — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:00Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 11 relationships.
