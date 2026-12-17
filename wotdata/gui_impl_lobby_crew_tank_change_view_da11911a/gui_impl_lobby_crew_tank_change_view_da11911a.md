# gui.impl.lobby.crew.tank_change_view runtime API

- Module: gui.impl.lobby.crew.tank_change_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:02Z
- Symbols: 183
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tank_change_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BaseCrewView", 
    "FilterPanelType", 
    "FilterPanelWidget", 
    "FilterState", 
    "GRADE_PREMIUM", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IPlatoonController", 
    "IRestoreController", 
    "MAX_ROLE_LEVEL", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "R", 
    "SEARCH_MAX_LENGTH", 
    "SOUNDS", 
    "SoundGroups", 
    "TankChangeVehicleModel", 
    "TankChangeView", 
    "TankChangeViewModel", 
    "VEHICLE_TAGS_FILTER", 
    "VehiclesDataProvider", 
    "ViewFlags", 
    "ViewSettings", 
    "args2params", 
    "backport", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "dialogs", 
    "fillVehicleModel", 
    "getVehicleGradeSettings", 
    "getVehicleLocationSettings", 
    "getVehicleTierSettings", 
    "getVehicleTypeSettings", 
    "showChangeCrewMember"
  ]
}

### gui.impl.lobby.crew.tank_change_view.BaseCrewView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_onLoading", 
    "_setBackButtonLabel", 
    "_updateViewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
  ]
}

### gui.impl.lobby.crew.tank_change_view.BaseCrewView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.BaseCrewView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.BaseCrewView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.BaseCrewView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tank_change_view.BaseCrewView._setBackButtonLabel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.BaseCrewView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.BaseCrewView._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.BaseCrewView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelType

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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget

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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onSearch

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.applyStateToModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.hasAppliedFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.refreshAmountInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.resetState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updateAmountInfo

- Kind: method
- Signature: (self, filteredAmount, totalAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updateFilterToggleCounter

- Kind: method
- Signature: (self, filterId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updateHasDiscountAlert

- Kind: method
- Signature: (self, hasDiscountAlert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updatePopoverGroupSettings

- Kind: method
- Signature: (self, popoverGroupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterState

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

### gui.impl.lobby.crew.tank_change_view.FilterState._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState", 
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

### gui.impl.lobby.crew.tank_change_view.FilterState._reinitState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState", 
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

### gui.impl.lobby.crew.tank_change_view.FilterState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState", 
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

### gui.impl.lobby.crew.tank_change_view.FilterState.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState", 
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

### gui.impl.lobby.crew.tank_change_view.FilterState.searchString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState"
}

### gui.impl.lobby.crew.tank_change_view.FilterState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState"
}

### gui.impl.lobby.crew.tank_change_view.FilterState.update

- Kind: method
- Signature: (self, groupID, fieldID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState", 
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

### gui.impl.lobby.crew.tank_change_view.GRADE_PREMIUM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tank_change_view.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.tank_change_view.IItemsCache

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

### gui.impl.lobby.crew.tank_change_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache"
}

### gui.impl.lobby.crew.tank_change_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache", 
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

### gui.impl.lobby.crew.tank_change_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache", 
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

### gui.impl.lobby.crew.tank_change_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache"
}

### gui.impl.lobby.crew.tank_change_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache", 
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

### gui.impl.lobby.crew.tank_change_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache", 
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

### gui.impl.lobby.crew.tank_change_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache"
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IRestoreController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.crew.tank_change_view.IRestoreController.getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IRestoreController.getMaxTankmenBufferLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IRestoreController.getTankmenBeingDeleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IRestoreController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newTankmenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.IRestoreController.getTankmenDeletedBySelling

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.MAX_ROLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.tank_change_view.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.tank_change_view.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.tank_change_view.SEARCH_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.tank_change_view.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "CONVERSION_AWARD", 
    "CREW_BOOKS_ENTRANCE", 
    "CREW_CHANGE_ROLE", 
    "CREW_LEARN_CLICK", 
    "CREW_PERK_UPGRADE", 
    "CREW_RESET_PERK_HUGE_LOSS", 
    "CREW_RESET_PERK_NO_LOSS", 
    "CREW_RESET_PERK_SELECTION", 
    "CREW_RESET_PERK_XP_LOSS", 
    "CREW_TANK_CLICK", 
    "CREW_TIPS_ERROR", 
    "CREW_TIPS_NOTIFICATION", 
    "MENTORING_LICENSE_AWARD", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "OVERLAY_SOUND_SPACE", 
    "STATE_PLACE", 
    "STATE_PLACE_BARRAKS", 
    "STATE_PLACE_HANGAR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getIsInInventory", 
    "getIsSelected", 
    "getIsTrainingAvailable", 
    "getIsWotPlusVehicle", 
    "setIsElite", 
    "setIsInInventory", 
    "setIsSelected", 
    "setIsTrainingAvailable", 
    "setIsWotPlusVehicle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.vehicle_model.VehicleModel"
  ]
}

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_vehicle_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_vehicle_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_vehicle_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_vehicle_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsTrainingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_vehicle_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsWotPlusVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_vehicle_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_vehicle_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsInInventory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_vehicle_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_vehicle_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsTrainingAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_vehicle_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsWotPlusVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_vehicle_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_TankChangeView__dataProvider", 
    "_TankChangeView__fillVehicleList", 
    "_TankChangeView__filterState", 
    "_TankChangeView__isValidForTraining", 
    "_TankChangeView__selectedTmanInvID", 
    "_TankChangeView__tankman", 
    "_TankChangeView__updateModelsData", 
    "_TankChangeView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_clear", 
    "_fillViewModel", 
    "_filterPanelWidget", 
    "_finalize", 
    "_findWidgetSlotNextIdx", 
    "_getCallbacks", 
    "_getEvents", 
    "_onEmptySlotClick", 
    "_onFilterStateUpdated", 
    "_onInventoryUpdate", 
    "_onLoading", 
    "_onMembersUpdate", 
    "_onResetFilters", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "_onVehicleSelected", 
    "_onVehicleUpdated", 
    "_setWidgets", 
    "createToolTip", 
    "getFilterTypeVehicle", 
    "getTooltipData", 
    "itemsCache", 
    "platoonCtrl", 
    "restore", 
    "selectedTmanInvID", 
    "tankman", 
    "vehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewView"
  ]
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._TankChangeView__fillVehicleList

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._TankChangeView__isValidForTraining

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._TankChangeView__updateModelsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._findWidgetSlotNextIdx

- Kind: method
- Signature: (self, tankmanID, slotIDX)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIDX"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onEmptySlotClick

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onFilterStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onResetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onTankmanSlotAutoSelect

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onTankmanSlotClick

- Kind: method
- Signature: (self, tankmanInvID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanInvID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onVehicleSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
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

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onVehicleUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._setWidgets

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView.getFilterTypeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView.getTooltipData

- Kind: method
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView.selectedTmanInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getNation", 
    "getVehicleList", 
    "getVehicleListType", 
    "onResetFilters", 
    "onVehicleSelected", 
    "setNation", 
    "setVehicleList"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel"
  ]
}

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.getVehicleList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.getVehicleListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.setVehicleList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterByVehicleGradeCriteria", 
    "_getFilterByVehicleLocationCriteria", 
    "_getFilterByVehicleTierCriteria", 
    "_getFilterByVehicleTypeCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSearchCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "items", 
    "reinit", 
    "tankman", 
    "updateRoot", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getConditionSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleGradeCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleLocationCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleTierCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleTypeCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getSearchCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "initial"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankman", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.updateRoot

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

### gui.impl.lobby.crew.tank_change_view.ViewFlags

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

### gui.impl.lobby.crew.tank_change_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewFlags", 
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

### gui.impl.lobby.crew.tank_change_view.ViewSettings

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

### gui.impl.lobby.crew.tank_change_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewSettings", 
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

### gui.impl.lobby.crew.tank_change_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewSettings"
}

### gui.impl.lobby.crew.tank_change_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewSettings"
}

### gui.impl.lobby.crew.tank_change_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewSettings"
}

### gui.impl.lobby.crew.tank_change_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewSettings"
}

### gui.impl.lobby.crew.tank_change_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewSettings"
}

### gui.impl.lobby.crew.tank_change_view.args2params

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

### gui.impl.lobby.crew.tank_change_view.createBackportTooltipDecorator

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
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.fillVehicleModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "vehicleItem", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/vehicle_model_helpers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tank_change_view.getVehicleGradeSettings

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

### gui.impl.lobby.crew.tank_change_view.getVehicleLocationSettings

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

### gui.impl.lobby.crew.tank_change_view.getVehicleTierSettings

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

### gui.impl.lobby.crew.tank_change_view.getVehicleTypeSettings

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

### gui.impl.lobby.crew.tank_change_view.showChangeCrewMember

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "slotIdx", 
      "vehicleInvID", 
      "parentLayoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1089, 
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

- gui.impl.lobby.crew.tank_change_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.BaseCrewView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.BaseCrewView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.BaseCrewView._setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.BaseCrewView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.BaseCrewView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.FilterPanelType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.applyStateToModel (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.hasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.refreshAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.resetState (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updateAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updateFilterToggleCounter (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updateHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updatePopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.FilterState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IRestoreController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsInInventory (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsTrainingAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsWotPlusVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsInInventory (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsTrainingAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsWotPlusVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.vehicle_model.VehicleModel (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.getVehicleList (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.getVehicleListType (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.setVehicleList (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._TankChangeView__fillVehicleList (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._TankChangeView__isValidForTraining (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._TankChangeView__updateModelsData (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._clear (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._findWidgetSlotNextIdx (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._onVehicleSelected (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._onVehicleUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView.getFilterTypeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.TankChangeView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.TankChangeView.selectedTmanInvID (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.TankChangeView.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.TankChangeView.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.TankChangeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.TankChangeView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewView (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleGradeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleTierCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleTypeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getSearchCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.items (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.updateRoot (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tank_change_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tank_change_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.crew.tank_change_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.tank_change_view — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.crew.tank_change_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:02Z | runtime_introspection | Read-only REPL inventory: 183 symbols and 173 relationships.
