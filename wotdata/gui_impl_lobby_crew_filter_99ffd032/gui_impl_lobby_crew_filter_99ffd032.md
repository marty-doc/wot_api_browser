# gui.impl.lobby.crew.filter runtime API

- Module: gui.impl.lobby.crew.filter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:56Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.filter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "DataCardFilter", 
    "FilterGroupSettings", 
    "FilterState", 
    "FilterToggleButtonModel", 
    "FilterToggleGroupModel", 
    "GRADE_ELITE", 
    "GRADE_PREMIUM", 
    "GRADE_PRIMARY", 
    "GUI_NATIONS", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "R", 
    "SEARCH_MAX_LENGTH", 
    "TANKMEN_ROLES_ORDER_DICT", 
    "TankmanKind", 
    "TankmanLocation", 
    "ToggleButtonSettings", 
    "ToggleGroupType", 
    "VEHICLE_GRADES", 
    "VEHICLE_LOCATION_IN_HANGAR", 
    "VEHICLE_TYPES_ORDER", 
    "_createTankmanKindToggle", 
    "_getTankmanLocationToggles", 
    "data_providers", 
    "filter_panel_widget", 
    "getNationSettings", 
    "getPersonalDataCardTypeSettings", 
    "getTankmanKindSettings", 
    "getTankmanLocationSettings", 
    "getTankmanRoleSettings", 
    "getVehicleGradeSettings", 
    "getVehicleLocationSettings", 
    "getVehicleTierSettings", 
    "getVehicleTypeSettings", 
    "state", 
    "typing"
  ]
}

### gui.impl.lobby.crew.filter.DataCardFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DOCUMENT", 
    "SUITABLESKIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.filter.FilterGroupSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.FilterGroupSettings.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterGroupSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUPS", 
    "_clear", 
    "_reinitState", 
    "clear", 
    "reinit", 
    "searchString", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.FilterState._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterState._reinitState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialState"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterState.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterState.searchString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.FilterState"
}

### gui.impl.lobby.crew.filter.FilterState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.FilterState"
}

### gui.impl.lobby.crew.filter.FilterState.update

- Kind: method
- Signature: (self, groupID, fieldID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupID", 
      "fieldID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleButtonModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getCounter", 
    "getIcon", 
    "getId", 
    "getIsSelected", 
    "getTooltipType", 
    "setCounter", 
    "setIcon", 
    "setId", 
    "setIsSelected", 
    "tooltip"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.filter.FilterToggleButtonModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_button_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.getCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_button_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_button_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_button_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_button_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.getTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_button_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.setCounter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_button_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_button_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_button_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_button_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel"
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getFilters", 
    "getFiltersType", 
    "getHasDiscount", 
    "getId", 
    "getLabel", 
    "getType", 
    "setFilters", 
    "setHasDiscount", 
    "setId", 
    "setLabel", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_group_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_group_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.getFiltersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_group_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.getHasDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_group_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_group_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_group_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_group_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.setFilters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_group_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.setHasDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_group_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_group_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_group_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/filter_toggle_group_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.GRADE_ELITE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.filter.GRADE_PREMIUM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.filter.GRADE_PRIMARY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.filter.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.filter.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.filter.SEARCH_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.filter.TankmanKind

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISMISSED", 
    "RECRUIT", 
    "TANKMAN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.filter.TankmanLocation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISMISSED", 
    "INBARRACKS", 
    "INTANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.filter.ToggleButtonSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.ToggleButtonSettings.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.ToggleButtonSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.ToggleGroupType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "LOCATION", 
    "NATION", 
    "PERSONALDATATYPE", 
    "TANKMANKIND", 
    "TANKMANROLE", 
    "VEHICLECD", 
    "VEHICLEGRADE", 
    "VEHICLETIER", 
    "VEHICLETYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.filter.VEHICLE_LOCATION_IN_HANGAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.filter._createTankmanKindToggle

- Kind: function
- Signature: (tankmanKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankmanKind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter._getTankmanLocationToggles

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.getNationSettings

- Kind: function
- Signature: (customTooltipBody=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "customTooltipBody"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.getPersonalDataCardTypeSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.getTankmanKindSettings

- Kind: function
- Signature: (labelResId=0, options=, dismissedTooltipTargetId=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "labelResId", 
      "options", 
      "dismissedTooltipTargetId"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.getTankmanLocationSettings

- Kind: function
- Signature: (withTankmanKind=True, labelResId=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "withTankmanKind", 
      "labelResId"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.getTankmanRoleSettings

- Kind: function
- Signature: (hasDiscount=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hasDiscount"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.getVehicleGradeSettings

- Kind: function
- Signature: (options=, withLocation=False, labelResId=77620, tooltipDynAccessor=ResAccessor(resId=77655, path=R.strings.crew.filter.tooltip.vehicleGrade))
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "options", 
      "withLocation", 
      "labelResId", 
      "tooltipDynAccessor"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      "77620", 
      "<default:_wulf.ResAccessor>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.getVehicleLocationSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.getVehicleTierSettings

- Kind: function
- Signature: (labelResId=77617)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "labelResId"
    ], 
    "code_flags": 67, 
    "defaults": [
      "77617"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.getVehicleTypeSettings

- Kind: function
- Signature: (labelResId=77613, customTooltipBody=77652)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "labelResId", 
      "customTooltipBody"
    ], 
    "code_flags": 67, 
    "defaults": [
      "77613", 
      "77652"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 161, 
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

- gui.impl.lobby.crew.filter.DataCardFilter — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.FilterGroupSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterGroupSettings.pack (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterGroupSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.filter.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.filter.FilterState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleButtonModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleButtonModel.getCounter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleButtonModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleButtonModel.getId (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleButtonModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleButtonModel.getTooltipType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleButtonModel.setCounter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleButtonModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleButtonModel.setId (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleButtonModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.FilterToggleButtonModel.tooltip (Runtime property descriptor)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleGroupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleGroupModel.getFilters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleGroupModel.getFiltersType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleGroupModel.getHasDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleGroupModel.getId (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleGroupModel.getLabel (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleGroupModel.getType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleGroupModel.setFilters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleGroupModel.setHasDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleGroupModel.setId (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleGroupModel.setLabel (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.FilterToggleGroupModel.setType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.filter.TankmanKind — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.TankmanLocation — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.ToggleButtonSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.ToggleButtonSettings.pack (Runtime class dictionary)
- gui.impl.lobby.crew.filter.ToggleButtonSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.ToggleGroupType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter — IMPORTS → gui.impl.lobby.crew.filter.data_providers (Runtime module namespace reference)
- gui.impl.lobby.crew.filter — IMPORTS → gui.impl.lobby.crew.filter.filter_panel_widget (Runtime module namespace reference)
- gui.impl.lobby.crew.filter — IMPORTS → gui.impl.lobby.crew.filter.state (Runtime module namespace reference)
- gui.impl.lobby.crew.filter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:56Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 45 relationships.
