# gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis runtime API

- Module: gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:03Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BaseMechanicFactory", 
    "VehicleMechanicFactory", 
    "VehicleMechanicKeys", 
    "absolute_import"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory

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

### gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory", 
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

### gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory._getMechanicsParams

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory", 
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

### gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory", 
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

### gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.VehicleMechanicFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getMechanicsChecks", 
    "_getMechanicsParams"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.VehicleMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, _, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.VehicleMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "_", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/vehicle_mechanis.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.VehicleMechanicFactory._getMechanicsParams

- Kind: method
- Signature: (cls, _, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.VehicleMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "_", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/vehicle_mechanis.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.VehicleMechanicKeys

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory._getMechanicsParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.BaseMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.VehicleMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.VehicleMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.VehicleMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.VehicleMechanicFactory._getMechanicsParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.VehicleMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:03Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
