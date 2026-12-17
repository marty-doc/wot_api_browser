# gui.impl.lobby.crew.popovers.filter_popover_view runtime API

- Module: gui.impl.lobby.crew.popovers.filter_popover_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:01Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.popovers.filter_popover_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "DismissedToggleTooltip", 
    "Event", 
    "FilterPopoverView", 
    "FilterPopoverViewModel", 
    "FilterState", 
    "FilterToggleGroupModel", 
    "IItemsCache", 
    "PopOverViewImpl", 
    "R", 
    "ViewSettings", 
    "args2params", 
    "dependency", 
    "typing"
  ]
}

### gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/dismissed_toggle_tooltip.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/dismissed_toggle_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView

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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView._FilterPopoverView__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView._FilterPopoverView__onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView._FilterPopoverView__onUpdateFilter

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView.updateGroupSettings

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getCanResetFilter", 
    "getFilterGroups", 
    "getFilterGroupsType", 
    "getShowResetBtn", 
    "getTitle", 
    "onResetFilter", 
    "onUpdateFilter", 
    "setCanResetFilter", 
    "setFilterGroups", 
    "setShowResetBtn", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/popovers/filter_popover_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.getCanResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/popovers/filter_popover_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.getFilterGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/popovers/filter_popover_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.getFilterGroupsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/popovers/filter_popover_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.getShowResetBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/popovers/filter_popover_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/popovers/filter_popover_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.setCanResetFilter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/popovers/filter_popover_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.setFilterGroups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/popovers/filter_popover_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.setShowResetBtn

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/popovers/filter_popover_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/popovers/filter_popover_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterState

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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterState._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterState", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterState._reinitState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterState", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterState", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterState.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterState", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterState.searchString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterState"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterState"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterState.update

- Kind: method
- Signature: (self, groupID, fieldID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterState", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel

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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.getFiltersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.getHasDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.setFilters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.setHasDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.PopOverViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.popovers.filter_popover_view.PopOverViewImpl.isCloseBtnVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.PopOverViewImpl"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings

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

### gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings", 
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

### gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings"
}

### gui.impl.lobby.crew.popovers.filter_popover_view.args2params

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

- gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.DismissedToggleTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.getCanResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.getFilterGroups (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.getFilterGroupsType (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.getShowResetBtn (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.setCanResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.setFilterGroups (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.setShowResetBtn (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView._FilterPopoverView__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView._FilterPopoverView__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView._FilterPopoverView__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView.updateGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterPopoverView — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.getFilters (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.getFiltersType (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.getHasDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.getId (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.getLabel (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.getType (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.setFilters (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.setHasDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.setId (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.setLabel (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel.setType (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.FilterToggleGroupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.popovers.filter_popover_view.PopOverViewImpl — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.PopOverViewImpl — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.popovers.filter_popover_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.popovers.filter_popover_view — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.crew.popovers.filter_popover_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.popovers.filter_popover_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:01Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 66 relationships.
