# gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item runtime API

- Module: gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:07Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "GUIItem", 
    "GUI_SETTINGS", 
    "MechanicsEnum", 
    "MechanicsRank", 
    "ReprInjector", 
    "VEHICLE_MECHANICS_GUI_MAP", 
    "VehicleMechanicItem", 
    "absolute_import", 
    "typing", 
    "vehicles"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_compare", 
    "_intCD", 
    "_strCD", 
    "innationID", 
    "intCD", 
    "intCDO", 
    "itemTypeID", 
    "itemTypeName", 
    "itemsFactory", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "strCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.innationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.intCDO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.nationName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.nationUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.strCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.MechanicsEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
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
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "UNKNOWN", 
    "WHEELED_DASH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.MechanicsRank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GOLD", 
    "SILVER", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.ReprInjector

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

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.ReprInjector", 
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

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.ReprInjector", 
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

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleMechanicItem__getMechanicProperties", 
    "_VehicleMechanicItem__mechanic", 
    "_VehicleMechanicItem__vehIntCD", 
    "guiName", 
    "hasVideo", 
    "isHidden", 
    "mechanic", 
    "priority", 
    "rank", 
    "staticParams"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem._VehicleMechanicItem__getMechanicProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/vehicle_mechanic_item.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.guiName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.hasVideo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.mechanic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem"
}

### gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.staticParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.GUIItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.MechanicsEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.MechanicsRank — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.ReprInjector — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.ReprInjector.simple (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.ReprInjector — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.ReprInjector.withParent (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem._VehicleMechanicItem__getMechanicProperties (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.guiName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.hasVideo (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.mechanic (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.priority (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.rank (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem.staticParams (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item.VehicleMechanicItem — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.vehicle_mechanic_item — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:07Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 28 relationships.
