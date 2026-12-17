# gui.impl.lobby.crew.filter.filter_panel_widget runtime API

- Module: gui.impl.lobby.crew.filter.filter_panel_widget
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:57Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.filter.filter_panel_widget

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "Event", 
    "FilterPanelType", 
    "FilterPanelWidget", 
    "FilterPanelWidgetModel", 
    "FilterPopoverView", 
    "FilterState", 
    "PopOverWindow", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "WindowLayer", 
    "args2params", 
    "typing"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelType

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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_FilterPanelWidget__amountInfo", 
    "_FilterPanelWidget__fillModel", 
    "_FilterPanelWidget__hasDiscountAlert", 
    "_FilterPanelWidget__isSearchEnabled", 
    "_FilterPanelWidget__mainFilterSettings", 
    "_FilterPanelWidget__onPopoverStateUpdated", 
    "_FilterPanelWidget__onPopoverStatusChanged", 
    "_FilterPanelWidget__onResetFilter", 
    "_FilterPanelWidget__onSearch", 
    "_FilterPanelWidget__onUpdateFilter", 
    "_FilterPanelWidget__panelType", 
    "_FilterPanelWidget__popoverGroupSettings", 
    "_FilterPanelWidget__popoverTitle", 
    "_FilterPanelWidget__popoverTooltipBody", 
    "_FilterPanelWidget__popoverTooltipHeader", 
    "_FilterPanelWidget__popoverView", 
    "_FilterPanelWidget__searchPlaceholder", 
    "_FilterPanelWidget__searchString", 
    "_FilterPanelWidget__searchTooltipBody", 
    "_FilterPanelWidget__searchTooltipHeader", 
    "_FilterPanelWidget__showResetBtn", 
    "_FilterPanelWidget__state", 
    "_FilterPanelWidget__title", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "applyStateToModel", 
    "createPopOver", 
    "hasAppliedFilters", 
    "onPopoverTooltipCreated", 
    "refreshAmountInfo", 
    "resetState", 
    "updateAmountInfo", 
    "updateFilterToggleCounter", 
    "updateHasDiscountAlert", 
    "updatePopoverGroupSettings", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initial"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onSearch

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onUpdateFilter

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.applyStateToModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.hasAppliedFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.refreshAmountInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.resetState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updateAmountInfo

- Kind: method
- Signature: (self, filteredAmount, totalAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filteredAmount", 
      "totalAmount"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updateFilterToggleCounter

- Kind: method
- Signature: (self, filterId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterId", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updateHasDiscountAlert

- Kind: method
- Signature: (self, hasDiscountAlert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasDiscountAlert"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updatePopoverGroupSettings

- Kind: method
- Signature: (self, popoverGroupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "popoverGroupSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel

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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.amountInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getAmountInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getHasAppliedFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getHasDiscountAlert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getIsPopoverEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getIsPopoverHighlighted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getIsSearchEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getPanelType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getPopoverTooltipBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getPopoverTooltipHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchPlaceholder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchTooltipBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchTooltipHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setHasAppliedFilters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setHasDiscountAlert

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setIsPopoverEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setIsPopoverHighlighted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setIsSearchEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setPanelType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setPopoverTooltipBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setPopoverTooltipHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchPlaceholder

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchTooltipBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchTooltipHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_FilterPopoverView__canResetCallback", 
    "_FilterPopoverView__fillModel", 
    "_FilterPopoverView__groupSettings", 
    "_FilterPopoverView__onResetFilter", 
    "_FilterPopoverView__onStateUpdated", 
    "_FilterPopoverView__onUpdateFilter", 
    "_FilterPopoverView__showResetBtn", 
    "_FilterPopoverView__state", 
    "_FilterPopoverView__title", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "itemsCache", 
    "onTooltipCreated", 
    "updateGroupSettings", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._FilterPopoverView__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/popovers/filter_popover_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._FilterPopoverView__onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/popovers/filter_popover_view.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._FilterPopoverView__onUpdateFilter

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/popovers/filter_popover_view.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/popovers/filter_popover_view.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/popovers/filter_popover_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/popovers/filter_popover_view.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.updateGroupSettings

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/popovers/filter_popover_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState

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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState._reinitState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.searchString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.update

- Kind: method
- Signature: (self, groupID, fieldID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.PopOverWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "popOverModel"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.PopOverWindow.popOverModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.PopOverWindow"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl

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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings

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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings", 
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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getAmountInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getHasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getIsPopoverEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getIsPopoverHighlighted (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getIsSearchEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getPanelType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getPopoverTooltipBody (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getPopoverTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchPlaceholder (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchString (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchTooltipBody (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setHasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setIsPopoverEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setIsPopoverHighlighted (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setIsSearchEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setPanelType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setPopoverTooltipBody (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setPopoverTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchPlaceholder (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchString (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchTooltipBody (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.amountInfo (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.filter (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onSearch (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.applyStateToModel (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.hasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.refreshAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.resetState (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updateAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updateFilterToggleCounter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updateHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updatePopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._FilterPopoverView__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._FilterPopoverView__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._FilterPopoverView__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.updateGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.PopOverWindow — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.filter_panel_widget.PopOverWindow.popOverModel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.PopOverWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewFlags — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.filter_panel_widget — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:57Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 102 relationships.
