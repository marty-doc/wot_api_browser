# gui.impl.lobby.blueprints.fragments_balance_content runtime API

- Module: gui.impl.lobby.blueprints.fragments_balance_content
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:05Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.impl.lobby.blueprints.fragments_balance_content

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "BlueprintBalanceContentModel", 
    "BlueprintScreenTooltips", 
    "BlueprintTypes", 
    "BlueprintsAllianceTooltipView", 
    "FragmentItemModel", 
    "FragmentsBalanceContent", 
    "IItemsCache", 
    "R", 
    "TOOLTIPS_CONSTANTS", 
    "ViewImpl", 
    "ViewSettings", 
    "createTooltipData", 
    "dependency", 
    "g_clientUpdateManager", 
    "getNationalFragmentCD", 
    "logger", 
    "logging", 
    "nations"
  ]
}

### gui.impl.lobby.blueprints.fragments_balance_content.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getAllianceName", 
    "getIntelligenceBalanceType", 
    "intelligenceBalance", 
    "setAllianceName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.common_balance_content_model.CommonBalanceContentModel"
  ]
}

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_balance_content_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel.getAllianceName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_balance_content_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel.getIntelligenceBalanceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_balance_content_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel.intelligenceBalance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel"
}

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel.setAllianceName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_balance_content_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintScreenTooltips

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TOOLTIP_BLUEPRINT", 
    "TOOLTIP_BLUEPRINT_CONVERT_COUNT", 
    "TOOLTIP_BLUEPRINT_ITEM_PLACE", 
    "TOOLTIP_XP_DISCOUNT", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintScreenTooltips._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.BlueprintScreenTooltips", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_tooltips.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintTypes

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BlueprintsAllianceTooltipView__itemsCache", 
    "_BlueprintsAllianceTooltipView__setPriceOptions", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView._BlueprintsAllianceTooltipView__setPriceOptions

- Kind: method
- Signature: (self, arrayModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arrayModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprints_alliance_tooltip_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprints_alliance_tooltip_view.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView"
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getFragmentCD", 
    "getIcon", 
    "getSpecialIcon", 
    "getValue", 
    "setFragmentCD", 
    "setIcon", 
    "setSpecialIcon", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/fragment_item_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.getFragmentCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/fragment_item_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/fragment_item_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.getSpecialIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/fragment_item_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/fragment_item_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.setFragmentCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/fragment_item_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/fragment_item_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.setSpecialIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/fragment_item_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/fragment_item_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FragmentsBalanceContent__getFragmentCount", 
    "_FragmentsBalanceContent__getTooltipData", 
    "_FragmentsBalanceContent__itemsCache", 
    "_FragmentsBalanceContent__onUpdateBlueprints", 
    "_FragmentsBalanceContent__updateModel", 
    "_FragmentsBalanceContent__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent._FragmentsBalanceContent__getFragmentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent._FragmentsBalanceContent__getTooltipData

- Kind: method
- Signature: (self, ttId, fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ttId", 
      "fragmentCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent._FragmentsBalanceContent__onUpdateBlueprints

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent._FragmentsBalanceContent__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent"
}

### gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache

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

### gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache"
}

### gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache"
}

### gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache"
}

### gui.impl.lobby.blueprints.fragments_balance_content.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl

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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings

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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings", 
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

### gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings"
}

### gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings"
}

### gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings"
}

### gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings"
}

### gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings"
}

### gui.impl.lobby.blueprints.fragments_balance_content.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.impl.lobby.blueprints.fragments_balance_content.getNationalFragmentCD

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.fragments_balance_content.logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.blueprints.fragments_balance_content.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel.getAllianceName (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel.getIntelligenceBalanceType (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel.setAllianceName (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel — DECLARES_PROPERTY → gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel.intelligenceBalance (Runtime property descriptor)
- gui.impl.lobby.blueprints.fragments_balance_content.BlueprintBalanceContentModel — INHERITS → gui.impl.gen.view_models.views.common_balance_content_model.CommonBalanceContentModel (Runtime class __bases__)
- gui.impl.lobby.blueprints.fragments_balance_content.BlueprintScreenTooltips — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.BlueprintScreenTooltips._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.BlueprintScreenTooltips — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView._BlueprintsAllianceTooltipView__setPriceOptions (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView — DECLARES_PROPERTY → gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.blueprints.fragments_balance_content.BlueprintsAllianceTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.getFragmentCD (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.getSpecialIcon (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.getValue (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.setFragmentCD (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.setSpecialIcon (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel.setValue (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent._FragmentsBalanceContent__getFragmentCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent._FragmentsBalanceContent__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent._FragmentsBalanceContent__onUpdateBlueprints (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent._FragmentsBalanceContent__updateModel (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent._finalize (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent — DECLARES_PROPERTY → gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.blueprints.fragments_balance_content.FragmentsBalanceContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.blueprints.fragments_balance_content.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.blueprints.fragments_balance_content.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.blueprints.fragments_balance_content.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.blueprints.fragments_balance_content — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.blueprints.fragments_balance_content — EXPOSES_RUNTIME_INSTANCE → blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.impl.lobby.blueprints.fragments_balance_content — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.blueprints.fragments_balance_content — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.blueprints.fragments_balance_content — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.blueprints.fragments_balance_content — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:05Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 72 relationships.
