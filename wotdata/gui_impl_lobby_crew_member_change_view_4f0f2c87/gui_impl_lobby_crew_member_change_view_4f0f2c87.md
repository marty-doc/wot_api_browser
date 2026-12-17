# gui.impl.lobby.crew.member_change_view runtime API

- Module: gui.impl.lobby.crew.member_change_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:58Z
- Symbols: 227
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.member_change_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "BaseCrewView", 
    "BaseTankmanListView", 
    "CACHE_SYNC_REASON", 
    "CompoundDataProvider", 
    "FilterPanelType", 
    "FilterPanelWidget", 
    "FilterState", 
    "IItemsCache", 
    "IRestoreController", 
    "IShopRequester", 
    "ISpecialSoundCtrl", 
    "LOCK_REASON", 
    "MemberChangeTankmanModel", 
    "MemberChangeView", 
    "MemberChangeViewModel", 
    "NO_SLOT", 
    "NO_VEHICLE_ID", 
    "Persistor", 
    "R", 
    "RecruitsChangeDataProvider", 
    "TankmanCardState", 
    "TankmanKind", 
    "TankmenChangeDataProvider", 
    "VehicleSkillPreviewParamsPresenter", 
    "ViewFlags", 
    "ViewSettings", 
    "args2params", 
    "dependency", 
    "dialogs", 
    "discountPercent", 
    "factory", 
    "fillVehicleInfo", 
    "g_playerEvents", 
    "getTankmanKindSettings", 
    "getTankmanLocationSettings", 
    "getTankmanRoleSettings", 
    "getVehicleTierSettings", 
    "getVehicleTypeSettings", 
    "restore_contoller", 
    "setRecruitTankmanModel", 
    "setTankmanModel", 
    "setTmanSkillsModel", 
    "showRecruitWindow"
  ]
}

### gui.impl.lobby.crew.member_change_view.BaseCrewView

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

### gui.impl.lobby.crew.member_change_view.BaseCrewView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseCrewView", 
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

### gui.impl.lobby.crew.member_change_view.BaseCrewView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseCrewView", 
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

### gui.impl.lobby.crew.member_change_view.BaseCrewView._setBackButtonLabel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseCrewView", 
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

### gui.impl.lobby.crew.member_change_view.BaseCrewView._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseCrewView", 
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

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillRecruitCard", 
    "_fillRecruits", 
    "_fillTankmanCard", 
    "_fillTankmen", 
    "_fillVisibleCards", 
    "_filterState", 
    "_finalize", 
    "_getEvents", 
    "_onLoadCards", 
    "_onPlayVoiceover", 
    "_onTankmanRestore", 
    "_onTankmenBufferUpdated", 
    "_recruitsProvider", 
    "_tankmenProvider", 
    "appLoader", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView"
  ]
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillRecruitCard

- Kind: method
- Signature: (self, cardsList, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cardsList", 
      "recruitInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillRecruits

- Kind: method
- Signature: (self, cardsList, limit, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cardsList", 
      "limit", 
      "offset"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillTankmanCard

- Kind: method
- Signature: (self, cardsList, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cardsList", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillTankmen

- Kind: method
- Signature: (self, cardsList, limit, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cardsList", 
      "limit", 
      "offset"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillVisibleCards

- Kind: method
- Signature: (self, cardsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cardsList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._filterState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onLoadCards

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onPlayVoiceover

- Kind: method
- Signature: (self, recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recruitID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onTankmanRestore

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onTankmenBufferUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._recruitsProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._tankmenProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_onProviderDataChanged", 
    "initialItemsCount", 
    "itemsCount", 
    "reinit", 
    "subscribe", 
    "unsubscribe", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider._onProviderDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider.initialItemsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider"
}

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider.itemsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider"
}

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider.reinit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.FilterPanelType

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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget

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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onSearch

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.applyStateToModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.hasAppliedFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.refreshAmountInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.resetState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updateAmountInfo

- Kind: method
- Signature: (self, filteredAmount, totalAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updateFilterToggleCounter

- Kind: method
- Signature: (self, filterId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updateHasDiscountAlert

- Kind: method
- Signature: (self, hasDiscountAlert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updatePopoverGroupSettings

- Kind: method
- Signature: (self, popoverGroupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterState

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

### gui.impl.lobby.crew.member_change_view.FilterState._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState", 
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

### gui.impl.lobby.crew.member_change_view.FilterState._reinitState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState", 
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

### gui.impl.lobby.crew.member_change_view.FilterState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState", 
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

### gui.impl.lobby.crew.member_change_view.FilterState.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState", 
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

### gui.impl.lobby.crew.member_change_view.FilterState.searchString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState"
}

### gui.impl.lobby.crew.member_change_view.FilterState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState"
}

### gui.impl.lobby.crew.member_change_view.FilterState.update

- Kind: method
- Signature: (self, groupID, fieldID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState", 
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

### gui.impl.lobby.crew.member_change_view.IItemsCache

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

### gui.impl.lobby.crew.member_change_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache"
}

### gui.impl.lobby.crew.member_change_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache", 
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

### gui.impl.lobby.crew.member_change_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache", 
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

### gui.impl.lobby.crew.member_change_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache"
}

### gui.impl.lobby.crew.member_change_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache", 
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

### gui.impl.lobby.crew.member_change_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache", 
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

### gui.impl.lobby.crew.member_change_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache"
}

### gui.impl.lobby.crew.member_change_view.IRestoreController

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

### gui.impl.lobby.crew.member_change_view.IRestoreController.getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IRestoreController", 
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

### gui.impl.lobby.crew.member_change_view.IRestoreController.getMaxTankmenBufferLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IRestoreController", 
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

### gui.impl.lobby.crew.member_change_view.IRestoreController.getTankmenBeingDeleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IRestoreController", 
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

### gui.impl.lobby.crew.member_change_view.IRestoreController.getTankmenDeletedBySelling

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IRestoreController", 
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

### gui.impl.lobby.crew.member_change_view.IShopRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "bestGoody", 
    "customRoleSlotChangeCost", 
    "defaults", 
    "getNotInShopProgressionLvlItems", 
    "getPersonalVehicleDiscountPrice", 
    "getPetCostWithDiscount", 
    "getPremiumCostWithDiscount", 
    "getTankmanCostItemPrices", 
    "getTankmanCostWithGoodyDiscount", 
    "getVehicleDiscountDescriptions", 
    "getVehicleSlotsItemPrice", 
    "isActionOnPremium", 
    "personalPremiumPacketsDiscounts", 
    "personalSlotDiscounts", 
    "personalTankmanDiscounts", 
    "personalVehicleDiscounts"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IShopCommonStats", 
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.bestGoody

- Kind: method
- Signature: (self, goodies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodies"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.customRoleSlotChangeCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "isRaw"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.getNotInShopProgressionLvlItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.getPersonalVehicleDiscountPrice

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.getPetCostWithDiscount

- Kind: method
- Signature: (self, petPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.getPremiumCostWithDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "premiumPacketDiscounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.getTankmanCostItemPrices

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.getTankmanCostWithGoodyDiscount

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.getVehicleDiscountDescriptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.getVehicleSlotsItemPrice

- Kind: method
- Signature: (self, currentSlotsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSlotsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.isActionOnPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.personalPremiumPacketsDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.personalSlotDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.personalTankmanDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

### gui.impl.lobby.crew.member_change_view.IShopRequester.personalVehicleDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclePublicInfo", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.member_change_view.LOCK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ANY_MASK", 
    "BREAKER", 
    "IN_QUEUE", 
    "NONE", 
    "ON_ARENA", 
    "PREBATTLE", 
    "UNIT"
  ], 
  "bases": []
}

### gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIsInSameVehicle", 
    "setIsInSameVehicle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.tankman_model.TankmanModel"
  ]
}

### gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_tankman_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel.getIsInSameVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_tankman_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel.setIsInSameVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_tankman_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_MemberChangeView__changeRoleAndEquipConfirm", 
    "_MemberChangeView__createTankmanModelByTankman", 
    "_MemberChangeView__equipTankman", 
    "_MemberChangeView__getPopoverGroupSettings", 
    "_MemberChangeView__isChangeRoleDiscountAvailable", 
    "_MemberChangeView__roleChangeDiscountPercent", 
    "_MemberChangeView__updateTankmanData", 
    "_MemberChangeView__updatedRoleChangeCost", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createDataProvider", 
    "_fillRecruitCard", 
    "_fillTankmanCard", 
    "_fillTankmen", 
    "_fillTankmenList", 
    "_fillViewModel", 
    "_fillVisibleCards", 
    "_filterState", 
    "_finalize", 
    "_getCallbacks", 
    "_getDefaultFilters", 
    "_getEvents", 
    "_onChangeSlotIdx", 
    "_onClose", 
    "_onCrewChanged", 
    "_onDataChanged", 
    "_onEmptySlotClick", 
    "_onFilterStateUpdated", 
    "_onItemsCacheSyncCompleted", 
    "_onLoading", 
    "_onPlayRecruitVoiceover", 
    "_onRecruitNewTankman", 
    "_onRecruitSelected", 
    "_onResetFilters", 
    "_onTankmanRestore", 
    "_onTankmanSelected", 
    "_onVehicleLockChanged", 
    "_onWidgetChangeCrewClick", 
    "_recruitsProvider", 
    "_setWidgets", 
    "_tankmenProvider", 
    "itemsCache", 
    "restore", 
    "selectSlot", 
    "specialSounds", 
    "viewModel", 
    "widgetAutoSelectSlot"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewView", 
    "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
  ]
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__changeRoleAndEquipConfirm

- Kind: method
- Signature: (self, newTankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newTankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__createTankmanModelByTankman

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__equipTankman

- Kind: method
- Signature: (self, newTankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newTankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__getPopoverGroupSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__isChangeRoleDiscountAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__roleChangeDiscountPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__updateTankmanData

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__updatedRoleChangeCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._createDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._fillRecruitCard

- Kind: method
- Signature: (self, cardsList, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cardsList", 
      "recruitInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._fillTankmanCard

- Kind: method
- Signature: (self, cardsList, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cardsList", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._fillTankmen

- Kind: method
- Signature: (self, cardsList, limit, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cardsList", 
      "limit", 
      "offset"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._fillTankmenList

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._fillVisibleCards

- Kind: method
- Signature: (self, cardsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cardsList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._filterState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._getDefaultFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onChangeSlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onCrewChanged

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onEmptySlotClick

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onFilterStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onItemsCacheSyncCompleted

- Kind: method
- Signature: (self, reason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onPlayRecruitVoiceover

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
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

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onRecruitNewTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onRecruitSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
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

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onResetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onTankmanRestore

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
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

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onTankmanSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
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

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onVehicleLockChanged

- Kind: method
- Signature: (self, _, lockReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "lockReason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onWidgetChangeCrewClick

- Kind: method
- Signature: (self, _, slotIdx, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "slotIdx", 
      "__"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._recruitsProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._setWidgets

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._tankmenProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView.selectSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView.widgetAutoSelectSlot

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_initialize", 
    "getHasCrew", 
    "getHasFilters", 
    "getIsRecruitDisabled", 
    "getItemsAmount", 
    "getItemsOffset", 
    "getNation", 
    "getRequiredRole", 
    "getRoleChangeDiscountPercent", 
    "getTankmanList", 
    "getTankmanListType", 
    "getVehicle", 
    "getVehicleInfoType", 
    "onLoadCards", 
    "onPlayRecruitVoiceover", 
    "onRecruitNewTankman", 
    "onRecruitSelected", 
    "onResetFilters", 
    "onTankmanRestore", 
    "onTankmanSelected", 
    "setHasCrew", 
    "setHasFilters", 
    "setIsRecruitDisabled", 
    "setItemsAmount", 
    "setItemsOffset", 
    "setNation", 
    "setRequiredRole", 
    "setRoleChangeDiscountPercent", 
    "setTankmanList", 
    "setVehicle", 
    "vehicleInfo"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel"
  ]
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getHasCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getHasFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getIsRecruitDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getItemsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getItemsOffset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getRequiredRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getRoleChangeDiscountPercent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getTankmanList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getTankmanListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setHasCrew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setHasFilters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setIsRecruitDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setItemsAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setItemsOffset

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setRequiredRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setRoleChangeDiscountPercent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setTankmanList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_view_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

### gui.impl.lobby.crew.member_change_view.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.member_change_view.NO_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.member_change_view.Persistor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Persistor__storableState", 
    "load", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.member_change_view.Persistor._Persistor__storableState

- Kind: method
- Signature: (self, stateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.Persistor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateDict"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.Persistor.load

- Kind: method
- Signature: (self, stateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.Persistor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateDict"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.Persistor.save

- Kind: method
- Signature: (self, stateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.Persistor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateDict"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_RecruitsChangeDataProvider__role", 
    "_RecruitsChangeDataProvider__tankman", 
    "_RecruitsChangeDataProvider__vehicle", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_getWrapper", 
    "_itemsGetter", 
    "reinit", 
    "role", 
    "tankman", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin", 
    "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
  ]
}

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._getWrapper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider", 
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
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tankman", 
      "role", 
      "bonusRoles"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider"
}

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider"
}

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider"
}

### gui.impl.lobby.crew.member_change_view.TankmanCardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "DISABLED", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.member_change_view.TankmanKind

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

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_TankmenChangeDataProvider__reorderRoles", 
    "_TankmenChangeDataProvider__role", 
    "_TankmenChangeDataProvider__rolesOrder", 
    "_TankmenChangeDataProvider__tankman", 
    "_TankmenChangeDataProvider__vehicle", 
    "_getFilterByLocationCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getInitialItems", 
    "_getSortKeyCriteria", 
    "_getWrapper", 
    "_itemsGetter", 
    "_locationStateKey", 
    "reinit", 
    "role", 
    "tankman", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin", 
    "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
  ]
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._TankmenChangeDataProvider__reorderRoles

- Kind: method
- Signature: (self, requiredRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requiredRole"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getFilterByLocationCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getInitialItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getWrapper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider", 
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
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._locationStateKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tankman", 
      "role", 
      "bonusRoles"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

### gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter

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
    "_getComparator", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "updateForSkill"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter"
  ]
}

### gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter._isAdditionalValueEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter._isExtraParamEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter.updateForSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillNames", 
      "highlightedSkills"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.ViewFlags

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

### gui.impl.lobby.crew.member_change_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewFlags", 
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

### gui.impl.lobby.crew.member_change_view.ViewSettings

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

### gui.impl.lobby.crew.member_change_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewSettings", 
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

### gui.impl.lobby.crew.member_change_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewSettings"
}

### gui.impl.lobby.crew.member_change_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewSettings"
}

### gui.impl.lobby.crew.member_change_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewSettings"
}

### gui.impl.lobby.crew.member_change_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewSettings"
}

### gui.impl.lobby.crew.member_change_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewSettings"
}

### gui.impl.lobby.crew.member_change_view.args2params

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

### gui.impl.lobby.crew.member_change_view.discountPercent

- Kind: function
- Signature: (value, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "defaultValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.fillVehicleInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehInfo", 
      "vehicle", 
      "separateIGRTag", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/vehicle_helper.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.crew.member_change_view.getTankmanKindSettings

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

### gui.impl.lobby.crew.member_change_view.getTankmanLocationSettings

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

### gui.impl.lobby.crew.member_change_view.getTankmanRoleSettings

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

### gui.impl.lobby.crew.member_change_view.getVehicleTierSettings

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

### gui.impl.lobby.crew.member_change_view.getVehicleTypeSettings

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

### gui.impl.lobby.crew.member_change_view.setRecruitTankmanModel

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.member_change_view.setTankmanModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "tm", 
      "tman", 
      "tmanNativeVeh", 
      "tmanVeh"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.setTmanSkillsModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "sm", 
      "tman", 
      "useOnlyFull", 
      "possibleSkillsLevels", 
      "fillBonusSkills", 
      "isRecruit", 
      "compVeh", 
      "customCrewName"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.member_change_view.showRecruitWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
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

- gui.impl.lobby.crew.member_change_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseCrewView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseCrewView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseCrewView._setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseCrewView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseCrewView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillRecruits (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onLoadCards (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onPlayVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onTankmanRestore (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onTankmenBufferUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.BaseTankmanListView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.BaseTankmanListView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.CompoundDataProvider._onProviderDataChanged (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.CompoundDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.CompoundDataProvider.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.CompoundDataProvider.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.CompoundDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.CompoundDataProvider.initialItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.CompoundDataProvider.itemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.FilterPanelType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onSearch (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget.applyStateToModel (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget.hasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget.refreshAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget.resetState (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updateAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updateFilterToggleCounter (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updateHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updatePopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.FilterPanelWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.FilterState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IRestoreController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IShopRequester.bestGoody (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IShopRequester.customRoleSlotChangeCost (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IShopRequester.getNotInShopProgressionLvlItems (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IShopRequester.getPersonalVehicleDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IShopRequester.getPetCostWithDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IShopRequester.getPremiumCostWithDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IShopRequester.getTankmanCostItemPrices (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IShopRequester.getTankmanCostWithGoodyDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IShopRequester.getVehicleDiscountDescriptions (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IShopRequester.getVehicleSlotsItemPrice (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.IShopRequester.isActionOnPremium (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.IShopRequester.personalPremiumPacketsDiscounts (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.IShopRequester.personalSlotDiscounts (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.IShopRequester.personalTankmanDiscounts (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IShopRequester — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.IShopRequester.personalVehicleDiscounts (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IShopRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.IShopRequester — INHERITS → skeletons.gui.shared.utils.requesters.IShopCommonStats (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel.getIsInSameVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel.setIsInSameVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.tankman_model.TankmanModel (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getHasCrew (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getHasFilters (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getIsRecruitDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getItemsAmount (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getItemsOffset (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getRequiredRole (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getRoleChangeDiscountPercent (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getTankmanList (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getTankmanListType (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setHasCrew (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setHasFilters (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setIsRecruitDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setItemsAmount (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setItemsOffset (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setRequiredRole (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setRoleChangeDiscountPercent (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setTankmanList (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__changeRoleAndEquipConfirm (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__createTankmanModelByTankman (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__equipTankman (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__getPopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__updateTankmanData (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__updatedRoleChangeCost (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._createDataProvider (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._fillTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._fillTankmenList (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._getDefaultFilters (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onChangeSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onCrewChanged (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onDataChanged (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onItemsCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onPlayRecruitVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onRecruitNewTankman (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onRecruitSelected (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onTankmanRestore (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onTankmanSelected (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onVehicleLockChanged (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._onWidgetChangeCrewClick (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView.selectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.MemberChangeView.widgetAutoSelectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__isChangeRoleDiscountAvailable (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__roleChangeDiscountPercent (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.MemberChangeView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.MemberChangeView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.MemberChangeView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.MemberChangeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewView (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.MemberChangeView — INHERITS → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.Persistor — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.Persistor._Persistor__storableState (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.Persistor — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.Persistor.load (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.Persistor — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.Persistor.save (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.Persistor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._getWrapper (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.role (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.TankmanCardState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.TankmanKind — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._TankmenChangeDataProvider__reorderRoles (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getFilterByLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getInitialItems (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getWrapper (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._locationStateKey (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.role (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter.updateForSkill (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.member_change_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.member_change_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.crew.member_change_view — IMPORTS → gui.game_control.restore_contoller (Runtime module namespace reference)
- gui.impl.lobby.crew.member_change_view — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.crew.member_change_view — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.crew.member_change_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:58Z | runtime_introspection | Read-only REPL inventory: 227 symbols and 219 relationships.
