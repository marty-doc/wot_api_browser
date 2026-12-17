# gui.impl.lobby.tank_setup.dialogs.main_content.main_contents runtime API

- Module: gui.impl.lobby.tank_setup.dialogs.main_content.main_contents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:38Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AmmunitionBuyMainContent", 
    "BaseSubModelView", 
    "ConfirmedItemWarningTypes", 
    "FittingTypes", 
    "MultipleItemsContent", 
    "NeedRepairMainContent", 
    "modulesSortFunction", 
    "typing"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AmmunitionBuyMainContent__filterCriteria", 
    "_AmmunitionBuyMainContent__lacksItem", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillItems", 
    "onLoading", 
    "updateFilter"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent._AmmunitionBuyMainContent__lacksItem

- Kind: method
- Signature: (self, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "array"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent._fillItems

- Kind: method
- Signature: (self, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "array"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent.updateFilter

- Kind: method
- Signature: (self, filterCriteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterCriteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_isLoaded", 
    "_removeListeners", 
    "_viewModel", 
    "finalize", 
    "initialize", 
    "isLoaded", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic", 
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.ConfirmedItemWarningTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEPENDS_ON_DEVICES", 
    "PAIR_MODIFICATIONS_WILL_BE_DEMOUNT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.FittingTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "EQUIPMENT", 
    "MODULE", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "POST_PROGRESSION_MODIFICATION", 
    "POST_PROGRESSION_PAIR_MODIFICATION", 
    "SHELL", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.FittingTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.FittingTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/constants/fitting_types.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_confirmedItemsPacker", 
    "_determineItemsType", 
    "_fillItems", 
    "_items", 
    "_itemsType", 
    "onLoading"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent._determineItemsType

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/multiple_items_content.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent._fillItems

- Kind: method
- Signature: (self, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "array"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/multiple_items_content.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/multiple_items_content.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.NeedRepairMainContent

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
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.NeedRepairMainContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.NeedRepairMainContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.NeedRepairMainContent.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.NeedRepairMainContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "repairPercentage"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.modulesSortFunction

- Kind: function
- Signature: (i1, i2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "i1", 
      "i2"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/dialog_helpers/ammunition_buy_helper.py", 
    "first_line": 17, 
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

- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent._AmmunitionBuyMainContent__lacksItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent._fillItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent.updateFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.AmmunitionBuyMainContent — INHERITS → gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.BaseSubModelView — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.ConfirmedItemWarningTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.FittingTypes — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.FittingTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.FittingTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent._determineItemsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent._fillItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.MultipleItemsContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.NeedRepairMainContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.NeedRepairMainContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.NeedRepairMainContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.NeedRepairMainContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents.NeedRepairMainContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.main_content.main_contents — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:38Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.
