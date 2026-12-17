# gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view runtime API

- Module: gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:39Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseFeatureTooltipView", 
    "BuyPriceModelBuilder", 
    "IItemsCache", 
    "PriceModelBuilder", 
    "R", 
    "RoleModel", 
    "RoleSlotTooltipView", 
    "RoleSlotTooltipViewModel", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_postProgressionVehicle", 
    "typing"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView._onLoading

- Kind: method
- Signature: (self, step, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/base_feature_tooltip_view.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView"
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "balance", 
      "checkBalanceAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "array", 
      "price", 
      "balance", 
      "checkBalanceAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "cls", 
      "priceModel", 
      "price", 
      "action", 
      "defPrice", 
      "checkBalanceAvailability", 
      "priceID", 
      "balance"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache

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

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache"
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache", 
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

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache", 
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

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache"
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache", 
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

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache", 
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

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache"
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_getCurrencyIterator", 
    "clearPriceModel", 
    "fillPriceItemModel", 
    "fillPriceModel", 
    "fillPriceModelByItemPrice", 
    "getPriceModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder._getCurrencyIterator

- Kind: method
- Signature: (cls, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "price"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.clearPriceModel

- Kind: method
- Signature: (cls, priceModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priceModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "array", 
      "price", 
      "checkBalanceAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "cls", 
      "priceModel", 
      "price", 
      "action", 
      "defPrice", 
      "checkBalanceAvailability", 
      "priceID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.fillPriceModelByItemPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "priceModel", 
      "itemPrice", 
      "checkBalanceAvailability", 
      "priceID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.getPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "price", 
      "action", 
      "defPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getRole", 
    "setId", 
    "setRole"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.setRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_RoleSlotTooltipView__fillRole", 
    "_RoleSlotTooltipView__fillRolesData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView._RoleSlotTooltipView__fillRole

- Kind: method
- Signature: (self, roleModel, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "roleModel", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/role_slot_tooltip_view.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView._RoleSlotTooltipView__fillRolesData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/role_slot_tooltip_view.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView._onLoading

- Kind: method
- Signature: (self, step, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/role_slot_tooltip_view.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView"
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "chosenRole", 
    "getAvailableRoles", 
    "getAvailableRolesType", 
    "getChosenRoleType", 
    "getMoneyShortageType", 
    "getPriceType", 
    "getSlots", 
    "getSlotsType", 
    "moneyShortage", 
    "price", 
    "setAvailableRoles", 
    "setSlots"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.tooltip.feature_tooltip_view_model.FeatureTooltipViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_slot_tooltip_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.chosenRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getAvailableRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_slot_tooltip_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getAvailableRolesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_slot_tooltip_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getChosenRoleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_slot_tooltip_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getMoneyShortageType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_slot_tooltip_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_slot_tooltip_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_slot_tooltip_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_slot_tooltip_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.moneyShortage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.setAvailableRoles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_slot_tooltip_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_slot_tooltip_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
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

- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder — INHERITS → gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.clearPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.fillPriceModelByItemPrice (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.getPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.getId (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.getRole (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.setId (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.setRole (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getAvailableRoles (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getAvailableRolesType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getChosenRoleType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getMoneyShortageType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.setAvailableRoles (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.chosenRole (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.moneyShortage (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.price (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.post_progression.tooltip.feature_tooltip_view_model.FeatureTooltipViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView._RoleSlotTooltipView__fillRole (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView._RoleSlotTooltipView__fillRolesData (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:39Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 50 relationships.
