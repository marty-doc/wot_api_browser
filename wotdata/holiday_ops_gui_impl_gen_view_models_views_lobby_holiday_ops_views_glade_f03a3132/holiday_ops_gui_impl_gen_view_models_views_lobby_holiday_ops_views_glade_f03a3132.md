# holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model runtime API

- Module: holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:54:08Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CollectState", 
    "Enum", 
    "HoResourceCollectorModel", 
    "ViewModel"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.CollectState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AVAILABLE", 
    "AVAILABLEEXTRA", 
    "COLLECTED", 
    "FINISHED", 
    "FINISHEDHIDDEN", 
    "UNAVAILABLE", 
    "UNAVAILABLEEXTRA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getBaseCollectAmount", 
    "getCollectState", 
    "getCooldown", 
    "getExtraCollectAmount", 
    "getIsTriggerHintAnimationShown", 
    "getSkippedDays", 
    "onCollect", 
    "onHideFinishedStatus", 
    "pollCollectCooldown", 
    "setBaseCollectAmount", 
    "setCollectState", 
    "setCooldown", 
    "setExtraCollectAmount", 
    "setIsTriggerHintAnimationShown", 
    "setSkippedDays"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.getBaseCollectAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.getCollectState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.getExtraCollectAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.getIsTriggerHintAnimationShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.getSkippedDays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.setBaseCollectAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.setCollectState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.setCooldown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.setExtraCollectAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.setIsTriggerHintAnimationShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.setSkippedDays

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_resource_collector_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel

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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel", 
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

- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.CollectState — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.Enum — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.Enum._convert (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.getBaseCollectAmount (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.getCollectState (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.getCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.getExtraCollectAmount (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.getIsTriggerHintAnimationShown (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.getSkippedDays (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.setBaseCollectAmount (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.setCollectState (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.setCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.setExtraCollectAmount (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.setIsTriggerHintAnimationShown (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel.setSkippedDays (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.HoResourceCollectorModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addArrayProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addBoolProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addCommand (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addMapProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addNumberProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addRealProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addResourceProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addStringProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._addViewProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getArray (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getBool (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getMap (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getNumber (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getReal (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getResource (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getString (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getValue (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getView (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._getViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setArray (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setBool (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setMap (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setNumber (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setReal (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setResource (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setString (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setValue (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setView (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel._setViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel.commit (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel.hold (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel.rollback (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel.transaction (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.ho_resource_collector_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:54:08Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 55 relationships.
