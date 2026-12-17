# gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:13:17Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Enum", 
    "FilterPanelType", 
    "FilterPanelWidgetModel", 
    "FilterToggleGroupModel", 
    "R", 
    "RangeModel", 
    "ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.Enum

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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.Enum", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BARRACKS", 
    "DEFAULT", 
    "MEMBERCHANGE", 
    "PERSONALDATA", 
    "TANKCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_initialize", 
    "amountInfo", 
    "filter", 
    "getAmountInfoType", 
    "getFilterType", 
    "getHasAppliedFilters", 
    "getHasDiscountAlert", 
    "getIsPopoverEnabled", 
    "getIsPopoverHighlighted", 
    "getIsSearchEnabled", 
    "getPanelType", 
    "getPopoverTooltipBody", 
    "getPopoverTooltipHeader", 
    "getSearchPlaceholder", 
    "getSearchString", 
    "getSearchTooltipBody", 
    "getSearchTooltipHeader", 
    "getTitle", 
    "onResetFilter", 
    "onSearch", 
    "onUpdateFilter", 
    "setHasAppliedFilters", 
    "setHasDiscountAlert", 
    "setIsPopoverEnabled", 
    "setIsPopoverHighlighted", 
    "setIsSearchEnabled", 
    "setPanelType", 
    "setPopoverTooltipBody", 
    "setPopoverTooltipHeader", 
    "setSearchPlaceholder", 
    "setSearchString", 
    "setSearchTooltipBody", 
    "setSearchTooltipHeader", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.amountInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel"
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel"
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getAmountInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getHasAppliedFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getHasDiscountAlert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getIsPopoverEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getIsPopoverHighlighted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getIsSearchEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getPanelType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getPopoverTooltipBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getPopoverTooltipHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getSearchPlaceholder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getSearchString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getSearchTooltipBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getSearchTooltipHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setHasAppliedFilters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setHasDiscountAlert

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setIsPopoverEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setIsPopoverHighlighted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setIsSearchEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setPanelType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setPopoverTooltipBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setPopoverTooltipHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setSearchPlaceholder

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setSearchString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setSearchTooltipBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setSearchTooltipHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/filter_panel_widget_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel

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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.getFiltersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.getHasDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.setFilters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.setHasDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getFrom", 
    "getTo", 
    "setFrom", 
    "setTo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/range_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel.getFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/range_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel.getTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/range_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel.setFrom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/range_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel.setTo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/range_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.Enum — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getAmountInfoType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getFilterType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getHasAppliedFilters (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getHasDiscountAlert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getIsPopoverEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getIsPopoverHighlighted (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getIsSearchEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getPanelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getPopoverTooltipBody (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getPopoverTooltipHeader (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getSearchPlaceholder (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getSearchString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getSearchTooltipBody (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getSearchTooltipHeader (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.getTitle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setHasAppliedFilters (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setHasDiscountAlert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setIsPopoverEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setIsPopoverHighlighted (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setIsSearchEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setPanelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setPopoverTooltipBody (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setPopoverTooltipHeader (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setSearchPlaceholder (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setSearchString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setSearchTooltipBody (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setSearchTooltipHeader (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.setTitle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.amountInfo (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel.filter (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterPanelWidgetModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.getFilters (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.getFiltersType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.getHasDiscount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.getId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.getLabel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.getType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.setFilters (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.setHasDiscount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.setId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.setLabel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel.setType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.FilterToggleGroupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel.getFrom (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel.getTo (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel.setFrom (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel.setTo (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.RangeModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.filter_panel_widget_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:13:17Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 92 relationships.
