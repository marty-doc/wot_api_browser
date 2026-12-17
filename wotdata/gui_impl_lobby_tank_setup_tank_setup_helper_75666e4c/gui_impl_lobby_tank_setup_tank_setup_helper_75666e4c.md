# gui.impl.lobby.tank_setup.tank_setup_helper runtime API

- Module: gui.impl.lobby.tank_setup.tank_setup_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:52Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.tank_setup_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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
  "attribute_count": 1, 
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
  "attribute_count": 7, 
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
  "attribute_count": 7, 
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
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/param_value_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getMechanic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/param_value_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/param_value_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/param_value_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setMechanic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/param_value_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/param_value_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/param_value_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_column_config_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_column_config_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getSubtype

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_column_config_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getWithRichTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_column_config_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getWithTextLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_column_config_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_column_config_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setSubtype

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_column_config_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setWithRichTooltip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_column_config_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setWithTextLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_column_config_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 6, 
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
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_subtypes_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getColumnConfigs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_subtypes_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getColumnConfigsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_subtypes_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getMechanic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_subtypes_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.setColumnConfigs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_subtypes_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.setMechanic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_subtypes_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_specification_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getMetricValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_specification_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getParamName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_specification_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_specification_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getValuesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_specification_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setMetricValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_specification_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setParamName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_specification_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setValues

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_specification_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.SlotCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 6, 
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
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock._unlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getHasVideo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setHasVideo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setPriority

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.clearLastSlotAction

- Kind: function
- Signature: (viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.createShellMechanicsModels

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shellMechanicItems", 
      "minPriority"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.createShellMechanicsSubtypesModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shellMechanicItems", 
      "minPriority"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.createShellSpecificationModel

- Kind: function
- Signature: (paramName, parameters, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "paramName", 
      "parameters", 
      "mechanic"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.fillVehicleMechanicModel

- Kind: function
- Signature: (mechanicModel, mechanicItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mechanicModel", 
      "mechanicItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/vehicle_model_helpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.formatParameter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "parameterName", 
      "paramValue", 
      "parameterState", 
      "colorScheme", 
      "formatSettings", 
      "allowSmartRound", 
      "showZeroDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/formatters.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.getCategoriesMask

- Kind: function
- Signature: (categories)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "categories"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.playSlotActionSound

- Kind: function
- Signature: (setupName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setupName"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_sounds.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.setLastSlotAction

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "viewModel", 
      "vehicle", 
      "setupName", 
      "actionType", 
      "intCD", 
      "slotID", 
      "leftID", 
      "rightID", 
      "leftIntCD", 
      "rightIntCD"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1", 
      "-1", 
      "-1", 
      "-1", 
      "-1", 
      "-1"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.wg_async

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_helper.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T12:23:52Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 60 relationships.
