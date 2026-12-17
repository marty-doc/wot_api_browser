# gui.impl.auxiliary.tooltips.compensation_tooltip runtime API

- Module: gui.impl.auxiliary.tooltips.compensation_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:54Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.impl.auxiliary.tooltips.compensation_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CompensationTooltipContent", 
    "CrewSkinsCompensationTooltipContent", 
    "LootBoxCompensationTooltipModel", 
    "LootBoxCompensationTooltipTypes", 
    "LootBoxVehicleCompensationTooltipModel", 
    "VehicleCompensationTooltipContent", 
    "ViewImpl", 
    "absolute_import"
  ]
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent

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
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tooltips/compensation_tooltip.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent"
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.CrewSkinsCompensationTooltipContent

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
    "_initialize"
  ], 
  "bases": [
    "gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent"
  ]
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.CrewSkinsCompensationTooltipContent._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.CrewSkinsCompensationTooltipContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tooltips/compensation_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getCountBefore", 
    "getIconAfter", 
    "getIconBefore", 
    "getLabelAfter", 
    "getLabelBefore", 
    "getTooltipType", 
    "setBonusName", 
    "setCountBefore", 
    "setIconAfter", 
    "setIconBefore", 
    "setLabelAfter", 
    "setLabelBefore", 
    "setTooltipType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getBonusName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getCountBefore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getIconAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getIconBefore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getLabelAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getLabelBefore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getTooltipType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setBonusName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setCountBefore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setIconAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setIconBefore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setLabelAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setLabelBefore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setTooltipType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BASE", 
    "CREW_SKINS", 
    "VEHICLE", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_types.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setIsElite", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_compensation_tooltip_model.LootBoxCompensationTooltipModel"
  ]
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_vehicle_compensation_tooltip_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_vehicle_compensation_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_vehicle_compensation_tooltip_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_vehicle_compensation_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_vehicle_compensation_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_vehicle_compensation_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_vehicle_compensation_tooltip_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_vehicle_compensation_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_vehicle_compensation_tooltip_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.VehicleCompensationTooltipContent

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
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent"
  ]
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.VehicleCompensationTooltipContent._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.VehicleCompensationTooltipContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tooltips/compensation_tooltip.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.VehicleCompensationTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.VehicleCompensationTooltipContent"
}

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl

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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

### gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent — DECLARES_PROPERTY → gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.compensation_tooltip.CrewSkinsCompensationTooltipContent — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.CrewSkinsCompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.CrewSkinsCompensationTooltipContent — INHERITS → gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getBonusName (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getCountBefore (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getIconAfter (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getIconBefore (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getLabelAfter (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getLabelBefore (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.getTooltipType (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setBonusName (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setCountBefore (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setIconAfter (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setIconBefore (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setLabelAfter (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setLabelBefore (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel.setTooltipType (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipTypes — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipTypes._initialize (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxCompensationTooltipTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.getIsElite (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.getVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.getVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.setIsElite (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.setVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel.setVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.LootBoxVehicleCompensationTooltipModel — INHERITS → gui.impl.gen.view_models.views.loot_box_compensation_tooltip_model.LootBoxCompensationTooltipModel (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.compensation_tooltip.VehicleCompensationTooltipContent — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.VehicleCompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.VehicleCompensationTooltipContent — DECLARES_PROPERTY → gui.impl.auxiliary.tooltips.compensation_tooltip.VehicleCompensationTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.auxiliary.tooltips.compensation_tooltip.VehicleCompensationTooltipContent — INHERITS → gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.compensation_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:54Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 53 relationships.
