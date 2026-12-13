# gui.impl.gen.view_models.common.vehicle_mechanic_model runtime API

- Module: gui.impl.gen.view_models.common.vehicle_mechanic_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:54Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.common.vehicle_mechanic_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Enum", 
    "MechanicsEnum", 
    "MechanicsRank", 
    "VehicleMechanicModel", 
    "ViewModel"
  ]
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.impl.gen.view_models.common.vehicle_mechanic_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.Enum"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.MechanicsEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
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

### gui.impl.gen.view_models.common.vehicle_mechanic_model.MechanicsRank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MIN_SPECIAL_PRIORITY", 
    "_initialize", 
    "getHasVideo", 
    "getName", 
    "getPriority", 
    "getRank", 
    "setHasVideo", 
    "setName", 
    "setPriority", 
    "setRank"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.getHasVideo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.setHasVideo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.setPriority

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

### gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gen.view_models.common.vehicle_mechanic_model.Enum — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.MechanicsEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.MechanicsRank — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.getHasVideo (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.getName (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.getPriority (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.getRank (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.setHasVideo (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.setName (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.setPriority (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel.setRank (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.VehicleMechanicModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.common.vehicle_mechanic_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:54Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 52 relationships.
