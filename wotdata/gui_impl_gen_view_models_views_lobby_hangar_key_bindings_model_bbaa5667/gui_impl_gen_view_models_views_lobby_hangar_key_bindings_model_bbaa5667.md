# gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:14:06Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "KeyBindingsModel", 
    "SettingsModel", 
    "VehicleMenuKeyBindingsModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getVehicleMenuType", 
    "vehicleMenu"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/key_bindings_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel.getVehicleMenuType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/key_bindings_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel.vehicleMenu

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel"
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getReadOnly", 
    "onUpdateSetting", 
    "setReadOnly"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/settings_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel.getReadOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/settings_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel.setReadOnly

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/settings_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getAboutVehicle", 
    "getArmor", 
    "getCompare", 
    "getCustomization", 
    "getQuickService", 
    "getQuickTraining", 
    "getResearch", 
    "getRetrainCrew", 
    "getReturnCrew", 
    "getUpgrades", 
    "setAboutVehicle", 
    "setArmor", 
    "setCompare", 
    "setCustomization", 
    "setQuickService", 
    "setQuickTraining", 
    "setResearch", 
    "setRetrainCrew", 
    "setReturnCrew", 
    "setUpgrades"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getAboutVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getArmor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getCompare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getQuickService

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getQuickTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getResearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getRetrainCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getReturnCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getUpgrades

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setAboutVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setArmor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setCompare

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setCustomization

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setQuickService

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setQuickTraining

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setResearch

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setRetrainCrew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setReturnCrew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setUpgrades

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py", 
    "first_line": 57, 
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

- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel.getVehicleMenuType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel.vehicleMenu (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.KeyBindingsModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel.getReadOnly (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel.setReadOnly (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.SettingsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getAboutVehicle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getArmor (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getCompare (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getCustomization (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getQuickService (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getQuickTraining (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getResearch (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getRetrainCrew (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getReturnCrew (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.getUpgrades (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setAboutVehicle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setArmor (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setCompare (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setCustomization (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setQuickService (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setQuickTraining (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setResearch (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setRetrainCrew (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setReturnCrew (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel.setUpgrades (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.hangar.key_bindings_model.VehicleMenuKeyBindingsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:14:06Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 30 relationships.
