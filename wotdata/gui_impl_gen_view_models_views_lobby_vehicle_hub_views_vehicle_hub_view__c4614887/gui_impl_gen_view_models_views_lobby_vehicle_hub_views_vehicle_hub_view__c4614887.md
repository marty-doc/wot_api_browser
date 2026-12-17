# gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:17:37Z
- Symbols: 254
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ArmorModel", 
    "Array", 
    "ComparisonModel", 
    "MenuItemModel", 
    "ModulesModel", 
    "OverviewModel", 
    "ResearchPurchaseModel", 
    "RouterModel", 
    "StatsModel", 
    "VehSkillTreeModel", 
    "VehicleHubViewModel", 
    "VehicleInfoModel", 
    "ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_initialize", 
    "attacker", 
    "getAttackerType", 
    "getDragModuleMode", 
    "getMainArmor", 
    "getMainArmorType", 
    "getMainGradient", 
    "getNoDamage", 
    "getNoDamageType", 
    "getPenetrationChance", 
    "getPenetrationChanceType", 
    "getPenetrationGradient", 
    "getSelectedMode", 
    "getSpacedArmor", 
    "getSpacedArmorType", 
    "getSpacedGradient", 
    "getVehicleType", 
    "onAttackerClicked", 
    "onAttackerGunItemClick", 
    "onAttackerShellItemClick", 
    "onDragModule", 
    "onDragStateChanged", 
    "onGunItemClick", 
    "onModeChanged", 
    "onTurretItemClick", 
    "setDragModuleMode", 
    "setMainArmor", 
    "setMainGradient", 
    "setNoDamage", 
    "setPenetrationChance", 
    "setPenetrationGradient", 
    "setSelectedMode", 
    "setSpacedArmor", 
    "setSpacedGradient", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.attacker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getAttackerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getDragModuleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getMainArmor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getMainArmorType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getMainGradient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getNoDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getNoDamageType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getPenetrationChance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getPenetrationChanceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getPenetrationGradient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getSelectedMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getSpacedArmor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getSpacedArmorType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getSpacedGradient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setDragModuleMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setMainArmor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setMainGradient

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setNoDamage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setPenetrationChance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setPenetrationGradient

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setSelectedMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setSpacedArmor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setSpacedGradient

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CAN_NOT_COMPARE", 
    "DISABLED_FULL_BASKET", 
    "DISABLED_ON_SERVER", 
    "ENABLED", 
    "_initialize", 
    "getStatus", 
    "onAddToComparison", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/comparison_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/comparison_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/comparison_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getCounter", 
    "getTabName", 
    "setCounter", 
    "setTabName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/menu_item_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel.getCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/menu_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel.getTabName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/menu_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel.setCounter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/menu_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel.setTabName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/menu_item_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "fieldModificationModel", 
    "getCurrentResearchItems", 
    "getCurrentResearchItemsType", 
    "getFieldModificationModelType", 
    "getPrevResearchItems", 
    "getPrevResearchItemsType", 
    "getResearchItems", 
    "getResearchItemsType", 
    "onBuyAndInstallItem", 
    "onInstallItem", 
    "onSellItem", 
    "onUnlockItem", 
    "onVehicleChange", 
    "setCurrentResearchItems", 
    "setPrevResearchItems", 
    "setResearchItems"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.fieldModificationModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getCurrentResearchItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getCurrentResearchItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getFieldModificationModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getPrevResearchItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getPrevResearchItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getResearchItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getResearchItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.setCurrentResearchItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.setPrevResearchItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.setResearchItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getBenefits", 
    "getBenefitsType", 
    "getCrew", 
    "getCrewType", 
    "getCustomDescription", 
    "getHistoricalReference", 
    "getMechanics", 
    "getMechanicsType", 
    "onWatchMechanicsVideo", 
    "setBenefits", 
    "setCrew", 
    "setCustomDescription", 
    "setHistoricalReference", 
    "setMechanics"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getBenefits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getBenefitsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getCrewType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getCustomDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getHistoricalReference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getMechanics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getMechanicsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.setBenefits

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.setCrew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.setCustomDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.setHistoricalReference

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.setMechanics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "ACTION_DESC_NOT_ENOUGH_CREDITS", 
    "ACTION_DESC_NOT_ENOUGH_XP", 
    "ACTION_DESC_PARENT_MODULE_IS_LOCKED", 
    "ACTION_DESC_RESTORE_REQUESTED", 
    "ACTION_DESC_WALLET_UNAVAILABLE", 
    "ACTION_IN_GARAGE", 
    "ACTION_PURCHASE", 
    "ACTION_PURCHASE_CAN_VIEW_IN_GARAGE", 
    "ACTION_PURCHASE_LOOTBOX", 
    "ACTION_PURCHASE_SHOP", 
    "ACTION_READY_FOR_TRADE_IN", 
    "ACTION_RESEARCH", 
    "ACTION_RESTORE", 
    "ACTION_STATE_DISABLED", 
    "ACTION_STATE_ENABLED", 
    "ACTION_TO_LOOTBOX", 
    "_initialize", 
    "getAction", 
    "getActionState", 
    "getActionStateReason", 
    "getBlueprintFragments", 
    "getBlueprintTotal", 
    "getCanTradeIn", 
    "getCombatXp", 
    "getCooldownTimeLeft", 
    "getCurrency", 
    "getElite", 
    "getFreeXp", 
    "getNotInShopVehicle", 
    "getOldPrice", 
    "getPremium", 
    "getPrice", 
    "getPriceDiscount", 
    "getPromoFinishTime", 
    "getPromoTitle", 
    "getTimeLeft", 
    "onAction", 
    "onBlueprint", 
    "setAction", 
    "setActionState", 
    "setActionStateReason", 
    "setBlueprintFragments", 
    "setBlueprintTotal", 
    "setCanTradeIn", 
    "setCombatXp", 
    "setCooldownTimeLeft", 
    "setCurrency", 
    "setElite", 
    "setFreeXp", 
    "setNotInShopVehicle", 
    "setOldPrice", 
    "setPremium", 
    "setPrice", 
    "setPriceDiscount", 
    "setPromoFinishTime", 
    "setPromoTitle", 
    "setTimeLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getActionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getActionStateReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getBlueprintFragments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getBlueprintTotal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getCanTradeIn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getCombatXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getFreeXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getNotInShopVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getOldPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getPriceDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getPromoFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getPromoTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setAction

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setActionState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setActionStateReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setBlueprintFragments

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setBlueprintTotal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setCanTradeIn

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setCombatXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setCooldownTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setCurrency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setFreeXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setNotInShopVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setOldPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setPriceDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setPromoFinishTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setPromoTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getParams", 
    "getRoute", 
    "navigateBack", 
    "navigateTo", 
    "setParams", 
    "setRoute"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel.getRoute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel.setParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel.setRoute

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getShellParams", 
    "getShellParamsType", 
    "getSpecialMechanicParams", 
    "getSpecialMechanicParamsType", 
    "getSpecialMechanicType", 
    "setShellParams", 
    "setSpecialMechanicParams", 
    "specialMechanic"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/stats_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.getShellParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/stats_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.getShellParamsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/stats_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.getSpecialMechanicParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/stats_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.getSpecialMechanicParamsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/stats_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.getSpecialMechanicType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/stats_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.setShellParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/stats_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.setSpecialMechanicParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/stats_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.specialMechanic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "INITIAL", 
    "PRESTIGE", 
    "TREE", 
    "_initialize", 
    "getLocationId", 
    "getPrestigeType", 
    "getRewardScreenType", 
    "getTreeType", 
    "prestige", 
    "rewardScreen", 
    "setLocationId", 
    "tree"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.getLocationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.getPrestigeType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.getRewardScreenType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.getTreeType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.prestige

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.rewardScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.setLocationId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.tree

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ARMOR", 
    "MODULES", 
    "OVERVIEW", 
    "STATS", 
    "VEH_SKILL_TREE", 
    "_initialize", 
    "armorModel", 
    "comparisonModel", 
    "getArmorModelType", 
    "getComparisonModelType", 
    "getMenuItems", 
    "getMenuItemsType", 
    "getModulesModelType", 
    "getOverviewModelType", 
    "getResearchPurchaseModelType", 
    "getRouterType", 
    "getStatsModelType", 
    "getVehSkillTreeModelType", 
    "getVehicleInfoModelType", 
    "modulesModel", 
    "onMouseOver3dScene", 
    "onMoveSpace", 
    "onResize", 
    "overviewModel", 
    "researchPurchaseModel", 
    "router", 
    "setMenuItems", 
    "statsModel", 
    "vehSkillTreeModel", 
    "vehicleInfoModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.armorModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.comparisonModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getArmorModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getComparisonModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getMenuItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getMenuItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getModulesModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getOverviewModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getResearchPurchaseModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getStatsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getVehSkillTreeModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getVehicleInfoModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.modulesModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.overviewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.researchPurchaseModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.setMenuItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.statsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.vehSkillTreeModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.vehicleInfoModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel"
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_initialize", 
    "getFromWotPlus", 
    "getInventoryId", 
    "getIsElite", 
    "getIsPremium", 
    "getRentLeftBattles", 
    "getRentLeftTime", 
    "getRentLeftWins", 
    "getState", 
    "getTags", 
    "getVehicleId", 
    "getVehicleLongName", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleNation", 
    "getVehicleRole", 
    "getVehicleShortName", 
    "getVehicleType", 
    "setFromWotPlus", 
    "setInventoryId", 
    "setIsElite", 
    "setIsPremium", 
    "setRentLeftBattles", 
    "setRentLeftTime", 
    "setRentLeftWins", 
    "setState", 
    "setTags", 
    "setVehicleId", 
    "setVehicleLongName", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleNation", 
    "setVehicleRole", 
    "setVehicleShortName", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getFromWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getInventoryId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getRentLeftBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getRentLeftTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getRentLeftWins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleLongName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleShortName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setFromWotPlus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setInventoryId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setRentLeftBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setRentLeftTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setRentLeftWins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setTags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleLongName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleShortName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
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

- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getAttackerType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getDragModuleMode (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getMainArmor (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getMainArmorType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getMainGradient (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getNoDamage (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getNoDamageType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getPenetrationChance (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getPenetrationChanceType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getPenetrationGradient (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getSelectedMode (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getSpacedArmor (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getSpacedArmorType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getSpacedGradient (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.getVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setDragModuleMode (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setMainArmor (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setMainGradient (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setNoDamage (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setPenetrationChance (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setPenetrationGradient (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setSelectedMode (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setSpacedArmor (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.setSpacedGradient (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.attacker (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel.vehicle (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ArmorModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.addViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.clear (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.invalidate (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.remove (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.removeValues (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.reserve (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel.getStatus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel.setStatus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ComparisonModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel.getCounter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel.getTabName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel.setCounter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel.setTabName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.MenuItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getCurrentResearchItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getCurrentResearchItemsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getFieldModificationModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getPrevResearchItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getPrevResearchItemsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getResearchItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.getResearchItemsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.setCurrentResearchItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.setPrevResearchItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.setResearchItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel.fieldModificationModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ModulesModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getBenefits (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getBenefitsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getCrew (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getCrewType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getCustomDescription (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getHistoricalReference (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getMechanics (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.getMechanicsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.setBenefits (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.setCrew (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.setCustomDescription (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.setHistoricalReference (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel.setMechanics (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.OverviewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getAction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getActionState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getActionStateReason (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getBlueprintFragments (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getBlueprintTotal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getCanTradeIn (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getCombatXp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getCooldownTimeLeft (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getCurrency (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getElite (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getFreeXp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getNotInShopVehicle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getOldPrice (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getPrice (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getPriceDiscount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getPromoFinishTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getPromoTitle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.getTimeLeft (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setAction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setActionState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setActionStateReason (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setBlueprintFragments (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setBlueprintTotal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setCanTradeIn (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setCombatXp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setCooldownTimeLeft (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setCurrency (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setElite (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setFreeXp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setNotInShopVehicle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setOldPrice (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setPrice (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setPriceDiscount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setPromoFinishTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setPromoTitle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel.setTimeLeft (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ResearchPurchaseModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel.getParams (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel.getRoute (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel.setParams (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel.setRoute (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.RouterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.getShellParams (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.getShellParamsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.getSpecialMechanicParams (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.getSpecialMechanicParamsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.getSpecialMechanicType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.setShellParams (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.setSpecialMechanicParams (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel.specialMechanic (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.StatsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.getLocationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.getPrestigeType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.getRewardScreenType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.getTreeType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.setLocationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.prestige (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.rewardScreen (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel.tree (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehSkillTreeModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getArmorModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getComparisonModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getMenuItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getMenuItemsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getModulesModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getOverviewModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getResearchPurchaseModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getRouterType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getStatsModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getVehSkillTreeModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.getVehicleInfoModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.setMenuItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.armorModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.comparisonModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.modulesModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.overviewModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.researchPurchaseModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.router (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.statsModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.vehSkillTreeModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel.vehicleInfoModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleHubViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getFromWotPlus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getInventoryId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getIsElite (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getRentLeftBattles (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getRentLeftTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getRentLeftWins (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleShortName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.getVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setFromWotPlus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setInventoryId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setIsElite (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setRentLeftBattles (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setRentLeftTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setRentLeftWins (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleShortName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel.setVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.VehicleInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.vehicle_hub.views.vehicle_hub_view_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:17:37Z | runtime_introspection | Read-only REPL inventory: 254 symbols and 253 relationships.
