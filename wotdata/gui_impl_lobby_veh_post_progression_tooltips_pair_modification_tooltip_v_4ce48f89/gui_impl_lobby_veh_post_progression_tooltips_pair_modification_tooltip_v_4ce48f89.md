# gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view runtime API

- Module: gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:39Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BasePairModificationTooltipView", 
    "BonusModel", 
    "BonusValueModel", 
    "BuyPriceModelBuilder", 
    "CfgPairModificationTooltipView", 
    "CmpPairModificationTooltipView", 
    "CmpPanelPairModificationTooltipView", 
    "IItemsCache", 
    "ModificationModel", 
    "PairModificationTooltipViewModel", 
    "PriceModelBuilder", 
    "R", 
    "StepState", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BasePairModificationTooltipView__fillModifications", 
    "_BasePairModificationTooltipView__fillModifiers", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getState", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._BasePairModificationTooltipView__fillModifications

- Kind: method
- Signature: (self, modifications, pairModification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modifications", 
      "pairModification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/pair_modification_tooltip_view.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._BasePairModificationTooltipView__fillModifiers

- Kind: method
- Signature: (self, vehicle, modifiers, modification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "modifiers", 
      "modification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/pair_modification_tooltip_view.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._getState

- Kind: method
- Signature: (self, step, modificationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "step", 
      "modificationId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/pair_modification_tooltip_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._onLoading

- Kind: method
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "stepID", 
      "modificationId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/pair_modification_tooltip_view.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getLocaleName", 
    "getValues", 
    "getValuesType", 
    "setLocaleName", 
    "setValues"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.getLocaleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.getValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.getValuesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.setLocaleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.setValues

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MUL_VALUE", 
    "_initialize", 
    "getIsDebuff", 
    "getValue", 
    "getValueKey", 
    "getValueType", 
    "setIsDebuff", 
    "setValue", 
    "setValueKey", 
    "setValueType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getIsDebuff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getValueKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getValueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setIsDebuff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setValueKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setValueType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder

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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView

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
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView._onLoading

- Kind: method
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "stepID", 
      "modificationId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/pair_modification_tooltip_view.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView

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
    "_getState", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView._getState

- Kind: method
- Signature: (self, step, modificationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "step", 
      "modificationId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/pair_modification_tooltip_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView._onLoading

- Kind: method
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "stepID", 
      "modificationId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/pair_modification_tooltip_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPanelPairModificationTooltipView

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
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPanelPairModificationTooltipView._onLoading

- Kind: method
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPanelPairModificationTooltipView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "stepID", 
      "modificationId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/pair_modification_tooltip_view.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache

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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getPriceType", 
    "getRoleCategory", 
    "price", 
    "setRoleCategory"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/modification_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/modification_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.getRoleCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/modification_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.setRoleCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/modification_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getIsPriceExist", 
    "getLevel", 
    "getModifiersType", 
    "getMoneyShortageType", 
    "getMultiStepType", 
    "getNameRes", 
    "getPriceType", 
    "getShowCTABlock", 
    "modifiers", 
    "moneyShortage", 
    "multiStep", 
    "price", 
    "setIsPriceExist", 
    "setLevel", 
    "setNameRes", 
    "setShowCTABlock"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getIsPriceExist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getModifiersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getMoneyShortageType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getMultiStepType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getNameRes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getShowCTABlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.moneyShortage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.multiStep

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setIsPriceExist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setNameRes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setShowCTABlock

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/pair_modification_tooltip_view_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder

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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder._getCurrencyIterator

- Kind: method
- Signature: (cls, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.clearPriceModel

- Kind: method
- Signature: (cls, priceModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.fillPriceModelByItemPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.getPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.StepState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AVAILABLEPURCHASE", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNAVAILABLELOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl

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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings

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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings", 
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

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._BasePairModificationTooltipView__fillModifications (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._BasePairModificationTooltipView__fillModifiers (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._getState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.getLocaleName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.getValues (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.getValuesType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.setLocaleName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.setValues (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getIsDebuff (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getValueKey (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getValueType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setIsDebuff (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setValueKey (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setValueType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder — INHERITS → gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView._getState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPanelPairModificationTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPanelPairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPanelPairModificationTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.getRoleCategory (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.setRoleCategory (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.price (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel — INHERITS → gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getIsPriceExist (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getModifiersType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getMoneyShortageType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getMultiStepType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getNameRes (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getShowCTABlock (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setIsPriceExist (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setNameRes (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setShowCTABlock (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.modifiers (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.moneyShortage (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.multiStep (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.price (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.clearPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.fillPriceModelByItemPrice (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.getPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.StepState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:39Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 102 relationships.
