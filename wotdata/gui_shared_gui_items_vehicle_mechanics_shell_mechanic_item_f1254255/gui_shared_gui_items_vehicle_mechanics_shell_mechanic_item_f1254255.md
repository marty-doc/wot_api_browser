# gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item runtime API

- Module: gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:06Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ModuleMechanicItem", 
    "ReprInjector", 
    "ShellMechanicItem", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_SHELL_MECHANIC_PRIORITY", 
    "absolute_import", 
    "vehicles"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EXTRA_STATUSES", 
    "_GUI_SUPPORTED_MECHANICS", 
    "_mechanic", 
    "getExtraStatuses", 
    "guiName", 
    "isHidden", 
    "mechanic"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem.getExtraStatuses

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/module_mechanic_item.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem.guiName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem.mechanic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_GUI_SUPPORTED_MECHANICS", 
    "_ShellMechanicItem__mechanicSubtype", 
    "_ShellMechanicItem__rank", 
    "hasVideo", 
    "mechanicSubtype", 
    "priority", 
    "rank"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem.hasVideo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem.mechanicSubtype

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.VehicleMechanicKey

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

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.VehicleMechanicKey"
}

### gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.VehicleMechanicKeys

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

- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem.getExtraStatuses (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem.guiName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem.mechanic (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ModuleMechanicItem — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ReprInjector — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ReprInjector.simple (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ReprInjector — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ReprInjector.withParent (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem.hasVideo (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem.mechanicSubtype (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem.priority (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem.rank (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.ShellMechanicItem — INHERITS → gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.VehicleMechanicKey — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.shell_mechanic_item — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:06Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
