# gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view runtime API

- Module: gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:11Z
- Symbols: 158
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "ACTION_TYPES", 
    "AIMING_TIME_PROP_NAME", 
    "AUTORELOAD_TIME", 
    "AUTO_RELOAD_PROP_NAME", 
    "AUTO_SHOOT_CLIP_FIRE_RATE", 
    "BaseVehicleAdvancedParamsTooltipView", 
    "BaseVehicleParamsTooltipView", 
    "BonusCreationParams", 
    "CHASSIS_REPAIR_TIME", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "KPI", 
    "NoteThemeEnum", 
    "PIERCING_DISTANCES", 
    "R", 
    "RELOAD_TIME_PROP_NAME", 
    "RELOAD_TIME_SECS_PROP_NAME", 
    "ROCKET_ACCELERATION_ENGINE_POWER", 
    "SHOT_DISPERSION_ANGLE", 
    "TURBOSHAFT_ENGINE_POWER", 
    "TURBOSHAFT_INVISIBILITY_MOVING_FACTOR", 
    "TURBOSHAFT_INVISIBILITY_STILL_FACTOR", 
    "TYPE_CHECKING", 
    "ValueStyleEnum", 
    "VehicleAdvancedParamsTooltipView", 
    "VehicleAvgParamsTooltipView", 
    "VehicleParamsCategory", 
    "VehicleParamsItem", 
    "VehicleParamsNote", 
    "VehicleParamsTooltipViewModel", 
    "ViewImpl", 
    "ViewSettings", 
    "_BONUS_TYPES_ORDER", 
    "_CREW_ICON", 
    "_CREW_TYPES", 
    "_MULTI_KPI_PARAMS", 
    "_PARAMS_WITH_AGGREGATED_PENALTIES", 
    "_TYPE_ITEMS_COMPARATORS", 
    "_bonusCmp", 
    "_getBonusID", 
    "_getBonusName", 
    "_isDowngradedInstanceOfInstalled", 
    "_isUpgradedInstanceOfInstalled", 
    "_optDeviceCmp", 
    "backport", 
    "collections", 
    "combineParameterInfos", 
    "constants", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "getVehicleParameterText", 
    "i18n", 
    "isAppropriateVehicle", 
    "isRelativeParameter", 
    "isRomanNumberForbidden", 
    "isSituationalBonus", 
    "isTemperatureGun", 
    "param_formatter", 
    "parseIntCompactDescr", 
    "partial", 
    "perks", 
    "tankmen", 
    "vehicles"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ACTION_TYPES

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

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.AIMING_TIME_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.AUTORELOAD_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.AUTO_RELOAD_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.AUTO_SHOOT_CLIP_FIRE_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BaseVehicleAdvancedParamsTooltipView__getTitleStr", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getAutoReloadTimeDescription", 
    "_getAutoReloadTimeExtendedDescription", 
    "_getShotDispersionAngleDescription", 
    "_hasExtendedInfo"
  ], 
  "bases": [
    "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._BaseVehicleAdvancedParamsTooltipView__getTitleStr

- Kind: method
- Signature: (self, titleParamName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "titleParamName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._getShotDispersionAngleDescription

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._hasExtendedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_context", 
    "_extendedData", 
    "_fillModel", 
    "_formatValueText", 
    "_hasPerksBonuses", 
    "_onLoading", 
    "_paramName", 
    "_supportAdvanced", 
    "vehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView._formatValueText

- Kind: method
- Signature: (style, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "style", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BonusCreationParams(bnsType, bnsId, pInfo, scheme, isSituational, vehPostProgressionBonusLevels)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bnsId", 
    "bnsType", 
    "isSituational", 
    "pInfo", 
    "scheme", 
    "vehPostProgressionBonusLevels"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams", 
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

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BonusCreationParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams", 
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

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BonusCreationParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams", 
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

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.bnsId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.bnsType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.isSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.pInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.scheme

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.vehPostProgressionBonusLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.CHASSIS_REPAIR_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.DUAL_ACCURACY_COOLING_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.DUAL_GUN_CHARGE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.NoteThemeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AUTORELOADTIME", 
    "CONTENT", 
    "TEXTONLY", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.RELOAD_TIME_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.RELOAD_TIME_SECS_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ROCKET_ACCELERATION_ENGINE_POWER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.SHOT_DISPERSION_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.TURBOSHAFT_ENGINE_POWER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.TURBOSHAFT_INVISIBILITY_MOVING_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.TURBOSHAFT_INVISIBILITY_STILL_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ValueStyleEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GREENBRIGHT", 
    "RED", 
    "WHITEORANGE", 
    "WHITESPANISH", 
    "YELLOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_VehicleAdvancedParamsTooltipView__getBonusIcon", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillActiveVehicleParamItem", 
    "_fillBonuses", 
    "_fillFootNotes", 
    "_fillModel", 
    "_getAutoReloadTimeDescription", 
    "_getAutoReloadTimeExtendedDescription", 
    "_getTooltipGroupingForBonus", 
    "_hasExtendedInfo"
  ], 
  "bases": [
    "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._VehicleAdvancedParamsTooltipView__getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "bnsID", 
      "bnsType", 
      "vehPostProgressionBonusLevels", 
      "isVehSkillTree"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillActiveVehicleParamItem

- Kind: method
- Signature: (self, itemModel, bonusCreationParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemModel", 
      "bonusCreationParams"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillFootNotes

- Kind: method
- Signature: (self, model, hasSituational)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "hasSituational"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._getTooltipGroupingForBonus

- Kind: method
- Signature: (self, bonusType, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusType", 
      "bonusName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._hasExtendedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAvgParamsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AVG_TO_RANGE_PARAMETER_NAME", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAvgParamsTooltipView._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAvgParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "getTitle", 
    "setItems", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_category.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_category.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_category.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_category.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_category.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_category.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getAsteriskIcon", 
    "getIcon", 
    "getIsEnabled", 
    "getTitle", 
    "getValue", 
    "setAsteriskIcon", 
    "setIcon", 
    "setIsEnabled", 
    "setTitle", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_item.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getAsteriskIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_item.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_item.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_item.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_item.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_item.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setAsteriskIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_item.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_item.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_item.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_item.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_item.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getTheme", 
    "getTitle", 
    "setIcon", 
    "setTheme", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_note.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_note.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.getTheme

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_note.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_note.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_note.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.setTheme

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_note.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_note.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "getCategories", 
    "getCategoriesType", 
    "getDescription", 
    "getFooterNotes", 
    "getFooterNotesType", 
    "getHeaderNotes", 
    "getHeaderNotesType", 
    "getIcon", 
    "getIsAdvanced", 
    "getIsNotFullCrew", 
    "getPenalties", 
    "getPenaltiesType", 
    "getTitle", 
    "getUnitOfMeasurement", 
    "setCategories", 
    "setDescription", 
    "setFooterNotes", 
    "setHeaderNotes", 
    "setIcon", 
    "setIsAdvanced", 
    "setIsNotFullCrew", 
    "setPenalties", 
    "setTitle", 
    "setUnitOfMeasurement"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getCategories

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getCategoriesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getFooterNotes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getFooterNotesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getHeaderNotes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getHeaderNotesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getIsAdvanced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getIsNotFullCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getPenalties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getPenaltiesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getUnitOfMeasurement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setCategories

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setFooterNotes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setHeaderNotes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setIsAdvanced

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setIsNotFullCrew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setPenalties

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setUnitOfMeasurement

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/vehicle_params_tooltip_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._CREW_ICON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._bonusCmp

- Kind: function
- Signature: (x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "y"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._getBonusID

- Kind: function
- Signature: (bnsType, bnsId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bnsType", 
      "bnsId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._getBonusName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bnsType", 
      "bnsId", 
      "enabled", 
      "archetype", 
      "isVehSkillTree"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._isDowngradedInstanceOfInstalled

- Kind: function
- Signature: (installedDevices, deviceDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "installedDevices", 
      "deviceDescr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._isUpgradedInstanceOfInstalled

- Kind: function
- Signature: (installedDevices, deviceDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "installedDevices", 
      "deviceDescr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._optDeviceCmp

- Kind: function
- Signature: (x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "y"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.combineParameterInfos

- Kind: function
- Signature: (paramInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "paramInfos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.getVehicleParameterText

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "paramName", 
      "isTTC", 
      "isLong", 
      "isPositive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/param_name_helper.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.isAppropriateVehicle

- Kind: function
- Signature: (bonusName, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusName", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/bonus_helper.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.isRelativeParameter

- Kind: function
- Signature: (paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/formatters.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.isRomanNumberForbidden

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.isSituationalBonus

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonusName", 
      "bonusType", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/bonus_helper.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.isTemperatureGun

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
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.parseIntCompactDescr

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._BaseVehicleAdvancedParamsTooltipView__getTitleStr (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._getShotDispersionAngleDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._hasExtendedInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView — INHERITS → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView._formatValueText (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams._asdict (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams._make (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams._replace (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.bnsId (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.bnsType (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.isSituational (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.pInfo (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.scheme (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.vehPostProgressionBonusLevels (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.getDescriptionR (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.isDebuff (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.isPositive (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.name (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.situational (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.specValue (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.type (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.value (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.vehicleTypes (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.NoteThemeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ValueStyleEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._VehicleAdvancedParamsTooltipView__getBonusIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillActiveVehicleParamItem (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillFootNotes (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._getTooltipGroupingForBonus (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._hasExtendedInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView — INHERITS → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAvgParamsTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAvgParamsTooltipView._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAvgParamsTooltipView — INHERITS → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.getItems (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.getItemsType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.setItems (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getAsteriskIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getValue (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setAsteriskIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setValue (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.getTheme (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.setTheme (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getCategories (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getCategoriesType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getFooterNotes (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getFooterNotesType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getHeaderNotes (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getHeaderNotesType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getIsAdvanced (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getIsNotFullCrew (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getPenalties (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getPenaltiesType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getUnitOfMeasurement (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setCategories (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setFooterNotes (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setHeaderNotes (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setIsAdvanced (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setIsNotFullCrew (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setPenalties (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setUnitOfMeasurement (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view — IMPORTS → collections (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view — IMPORTS → constants (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view — IMPORTS → gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view — IMPORTS → items.perks (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:11Z | runtime_introspection | Read-only REPL inventory: 158 symbols and 136 relationships.
