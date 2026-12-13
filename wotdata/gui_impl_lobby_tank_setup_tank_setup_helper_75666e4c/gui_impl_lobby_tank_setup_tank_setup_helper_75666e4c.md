# gui.impl.lobby.tank_setup.tank_setup_helper runtime API

- Module: gui.impl.lobby.tank_setup.tank_setup_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:54Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.tank_setup_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "AsyncReturn", 
    "MEASURE_UNITS", 
    "MechanicState", 
    "MechanicsEnum", 
    "NONE_ID", 
    "ParamValueModel", 
    "ShellMechanicColumnConfigModel", 
    "ShellMechanicState", 
    "ShellMechanicSubtypesModel", 
    "ShellSpecificationModel", 
    "SlotCategories", 
    "TankSetupAsyncCommandLock", 
    "VEHICLE_MECHANICS_GUI_MAP", 
    "VehicleMechanicModel", 
    "_CATEGORY_MASK", 
    "_MECHANIC_STATES", 
    "_MECHANIC_SUBTYPE_TO_STATE", 
    "_logger", 
    "await_callback", 
    "clearLastSlotAction", 
    "createShellMechanicsModels", 
    "createShellMechanicsSubtypesModel", 
    "createShellSpecificationModel", 
    "fillVehicleMechanicModel", 
    "fillViewModelsArray", 
    "formatParameter", 
    "getCategoriesMask", 
    "i18n", 
    "logging", 
    "playSlotActionSound", 
    "setLastSlotAction", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_helper.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_helper.MechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "OFF", 
    "ON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_helper.MechanicsEnum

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

### gui.impl.lobby.tank_setup.tank_setup_helper.NONE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getMechanic", 
    "getState", 
    "getValue", 
    "setMechanic", 
    "setState", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getMechanic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setMechanic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getState", 
    "getSubtype", 
    "getWithRichTooltip", 
    "getWithTextLabel", 
    "setState", 
    "setSubtype", 
    "setWithRichTooltip", 
    "setWithTextLabel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getSubtype

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getWithRichTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getWithTextLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setSubtype

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setWithRichTooltip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setWithTextLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "OFF", 
    "ON", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getColumnConfigs", 
    "getColumnConfigsType", 
    "getMechanic", 
    "setColumnConfigs", 
    "setMechanic"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getColumnConfigs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getColumnConfigsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getMechanic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.setColumnConfigs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.setMechanic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getMetricValue", 
    "getParamName", 
    "getValues", 
    "getValuesType", 
    "setMetricValue", 
    "setParamName", 
    "setValues"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getMetricValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getParamName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getValuesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setMetricValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setParamName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setValues

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.SlotCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_TankSetupAsyncCommandLock__inProcess", 
    "_lock", 
    "_unlock", 
    "isLocked", 
    "tryAsyncCommand", 
    "tryAsyncCommandWithCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock._lock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock._unlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.tryAsyncCommand

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel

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

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getHasVideo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setHasVideo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setPriority

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

### gui.impl.lobby.tank_setup.tank_setup_helper._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.tank_setup.tank_setup_helper.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_helper.clearLastSlotAction

- Kind: function
- Signature: (viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_helper.createShellMechanicsModels

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_helper.createShellMechanicsSubtypesModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_helper.createShellSpecificationModel

- Kind: function
- Signature: (paramName, parameters, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_helper.fillVehicleMechanicModel

- Kind: function
- Signature: (mechanicModel, mechanicItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_helper.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_helper.formatParameter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_helper.getCategoriesMask

- Kind: function
- Signature: (categories)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_helper.playSlotActionSound

- Kind: function
- Signature: (setupName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_helper.setLastSlotAction

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_helper.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_helper.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.tank_setup_helper.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.MechanicState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.MechanicsEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getMechanic (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setMechanic (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getSubtype (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getWithRichTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getWithTextLabel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setSubtype (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setWithRichTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setWithTextLabel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicState — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getColumnConfigs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getColumnConfigsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getMechanic (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.setColumnConfigs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.setMechanic (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getMetricValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getParamName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getValues (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getValuesType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setMetricValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setParamName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setValues (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock._lock (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock._unlock (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.tryAsyncCommand (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.isLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getHasVideo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getPriority (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getRank (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setHasVideo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setPriority (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setRank (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.tank_setup_helper — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.tank_setup_helper — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.tank_setup_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:54Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 60 relationships.
