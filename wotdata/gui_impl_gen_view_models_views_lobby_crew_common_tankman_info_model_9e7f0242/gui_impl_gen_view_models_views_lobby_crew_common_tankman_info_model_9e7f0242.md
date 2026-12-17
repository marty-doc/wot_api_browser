# gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:13:11Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ComponentBaseModel", 
    "TankmanInfoModel", 
    "VehicleModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getComponentKey", 
    "setComponentKey"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/components/component_base_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel.getComponentKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/components/component_base_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel.setComponentKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/components/component_base_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_initialize", 
    "currentVehicle", 
    "getCurrentVehicleType", 
    "getDescription", 
    "getFullName", 
    "getHasPostProgression", 
    "getHasRetrainDiscount", 
    "getHasUniqueSound", 
    "getIconName", 
    "getInvId", 
    "getIsCrewLocked", 
    "getIsFemale", 
    "getIsInSkin", 
    "getIsPostProgressionAnimated", 
    "getIsWotPlusNativeVehicle", 
    "getNativeVehicleType", 
    "getRole", 
    "getSkillsEfficiency", 
    "nativeVehicle", 
    "onChangeVehicle", 
    "onPlayUniqueVoice", 
    "onRetrain", 
    "setDescription", 
    "setFullName", 
    "setHasPostProgression", 
    "setHasRetrainDiscount", 
    "setHasUniqueSound", 
    "setIconName", 
    "setInvId", 
    "setIsCrewLocked", 
    "setIsFemale", 
    "setIsInSkin", 
    "setIsPostProgressionAnimated", 
    "setIsWotPlusNativeVehicle", 
    "setRole", 
    "setSkillsEfficiency"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.components.component_base_model.ComponentBaseModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.currentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel"
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getCurrentVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getHasPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getHasRetrainDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getHasUniqueSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getInvId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getIsCrewLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getIsFemale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getIsInSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getIsPostProgressionAnimated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getIsWotPlusNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getNativeVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getSkillsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.nativeVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel"
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setFullName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setHasPostProgression

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setHasRetrainDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setHasUniqueSound

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setInvId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setIsCrewLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setIsFemale

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setIsInSkin

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setIsPostProgressionAnimated

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setIsWotPlusNativeVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setSkillsEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_info_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "AT_SPG", 
    "CHINA", 
    "COLLECTOR_VEHICLES_TAG", 
    "CZECH", 
    "EARN_CRYSTALS", 
    "FRANCE", 
    "GERMANY", 
    "HEAVY_TANK", 
    "ITALY", 
    "JAPAN", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "POLAND", 
    "PREMIUM_IGR_TAG", 
    "PREMIUM_TAG", 
    "SPECIAL", 
    "SPG", 
    "SWEDEN", 
    "UK", 
    "USA", 
    "USSR", 
    "WOT_PLUS_TAG", 
    "_initialize", 
    "getIsPremium", 
    "getLongName", 
    "getName", 
    "getNation", 
    "getRoleKey", 
    "getTags", 
    "getTechName", 
    "getTier", 
    "getType", 
    "getVehicleCD", 
    "setIsPremium", 
    "setLongName", 
    "setName", 
    "setNation", 
    "setRoleKey", 
    "setTags", 
    "setTechName", 
    "setTier", 
    "setType", 
    "setVehicleCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getLongName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getRoleKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getTechName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getVehicleCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setLongName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setRoleKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setTags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setTechName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setTier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setVehicleCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 153, 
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

- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel.getComponentKey (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel.setComponentKey (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.ComponentBaseModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getCurrentVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getDescription (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getFullName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getHasPostProgression (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getHasRetrainDiscount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getHasUniqueSound (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getIconName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getInvId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getIsCrewLocked (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getIsFemale (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getIsInSkin (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getIsPostProgressionAnimated (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getIsWotPlusNativeVehicle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getNativeVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.getSkillsEfficiency (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setDescription (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setFullName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setHasPostProgression (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setHasRetrainDiscount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setHasUniqueSound (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setIconName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setInvId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setIsCrewLocked (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setIsFemale (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setIsInSkin (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setIsPostProgressionAnimated (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setIsWotPlusNativeVehicle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.setSkillsEfficiency (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.currentVehicle (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel.nativeVehicle (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.TankmanInfoModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.components.component_base_model.ComponentBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getRoleKey (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getTechName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getTier (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.getVehicleCD (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setRoleKey (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setTechName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setTier (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel.setVehicleCD (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.tankman_info_model.VehicleModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:13:11Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 60 relationships.
