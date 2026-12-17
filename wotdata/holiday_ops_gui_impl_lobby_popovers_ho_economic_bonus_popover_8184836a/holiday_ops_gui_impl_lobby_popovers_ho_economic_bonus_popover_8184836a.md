# holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover runtime API

- Module: holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:24Z
- Symbols: 146
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "EconomicBonusHelper", 
    "HOEconomicBonusPopover", 
    "HOEconomicBonusSimpleTooltip", 
    "HoEconomicBonusModel", 
    "HoEconomicBonusPopoverModel", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "ISystemMessages", 
    "NyWidgetBonusTooltip", 
    "PopOverViewImpl", 
    "R", 
    "SyncDataKeys", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getXpBonusIDbyName", 
    "getXpBonusNameByID", 
    "str", 
    "toPrettyCumulativeBonusValue", 
    "viewitems"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EconomicBonusHelper__getBonuses", 
    "_EconomicBonusHelper__getBonusesDataByCounter", 
    "_EconomicBonusHelper__itemsCache", 
    "getBonusesDataByToken", 
    "getBonusesDataInventory", 
    "getMaxBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper._EconomicBonusHelper__getBonuses

- Kind: method
- Signature: (cls, counts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "counts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter

- Kind: method
- Signature: (cls, counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "counter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper.getBonusesDataByToken

- Kind: method
- Signature: (cls, tokenID, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper.getBonusesDataInventory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper.getMaxBonuses

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_HOEconomicBonusPopover__hoController", 
    "_HOEconomicBonusPopover__itemsCache", 
    "_HOEconomicBonusPopover__onDataUpdated", 
    "_HOEconomicBonusPopover__onEventStateChanged", 
    "_HOEconomicBonusPopover__onSelectBonus", 
    "_HOEconomicBonusPopover__systemMessages", 
    "_HOEconomicBonusPopover__updateEconomicBonus", 
    "_HOEconomicBonusPopover__updateSelectedBonus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__onDataUpdated

- Kind: method
- Signature: (self, keys, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "keys", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_economic_bonus_popover.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__onEventStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_economic_bonus_popover.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__onSelectBonus

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_economic_bonus_popover.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__updateEconomicBonus

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_economic_bonus_popover.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__updateSelectedBonus

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_economic_bonus_popover.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_economic_bonus_popover.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_economic_bonus_popover.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_economic_bonus_popover.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip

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

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ho_economic_bonus_simple_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getBonusValue", 
    "setBonusName", 
    "setBonusValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_economic_bonus_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.getBonusName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_economic_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.getBonusValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_economic_bonus_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.setBonusName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_economic_bonus_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.setBonusValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_economic_bonus_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBonusError", 
    "getEconomicBonuses", 
    "getEconomicBonusesType", 
    "getSelectedBonusName", 
    "onSelectBonus", 
    "setBonusError", 
    "setEconomicBonuses", 
    "setSelectedBonusName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/ho_economic_bonus_popover_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getBonusError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/ho_economic_bonus_popover_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getEconomicBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/ho_economic_bonus_popover_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getEconomicBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/ho_economic_bonus_popover_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getSelectedBonusName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/ho_economic_bonus_popover_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.setBonusError

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/ho_economic_bonus_popover_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.setEconomicBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/ho_economic_bonus_popover_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.setSelectedBonusName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/ho_economic_bonus_popover_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache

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

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_NyWidgetBonusTooltip__tooltipState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip._NyWidgetBonusTooltip__tooltipState

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_widget_bonus_tooltip.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_widget_bonus_tooltip.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_widget_bonus_tooltip.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.PopOverViewImpl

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

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.PopOverViewImpl.isCloseBtnVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.PopOverViewImpl"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.SyncDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings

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

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings", 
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

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.getXpBonusIDbyName

- Kind: function
- Signature: (xpBonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xpBonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.getXpBonusNameByID

- Kind: function
- Signature: (xpBonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xpBonusID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.decode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "encoding", 
      "errors"
    ], 
    "code_flags": 67, 
    "defaults": [
      "utf-8", 
      "strict"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.format_map

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.isidentifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.isprintable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.join

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.maketrans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keepends"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.translate

- Kind: method
- Signature: (self, table)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "table"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.toPrettyCumulativeBonusValue

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper._EconomicBonusHelper__getBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper.getBonusesDataByToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper.getBonusesDataInventory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper.getMaxBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__onEventStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__onSelectBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__updateEconomicBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__updateSelectedBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.getBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.getBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.setBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.setBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getBonusError (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getEconomicBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getEconomicBonusesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getSelectedBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.setBonusError (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.setEconomicBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.setSelectedBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.destroy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.pushMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.proto (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip._NyWidgetBonusTooltip__tooltipState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.PopOverViewImpl — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.PopOverViewImpl — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.SyncDataKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.decode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.encode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.endswith (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.find (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.format_map (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.index (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.isidentifier (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.isprintable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.join (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.maketrans (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.partition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.rfind (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.rpartition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.rsplit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.split (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.splitlines (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.startswith (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.translate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str — INHERITS → __builtin__.unicode (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:24Z | runtime_introspection | Read-only REPL inventory: 146 symbols and 142 relationships.
