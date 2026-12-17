# gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:15:17Z
- Symbols: 200
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AnimationState", 
    "Array", 
    "Enum", 
    "MainScreenState", 
    "MainViewModel", 
    "MissionsStateModel", 
    "NewOperationBanner", 
    "OperationModel", 
    "OperationStatusModel", 
    "SelectOperationModel", 
    "VehicleInfoModel", 
    "ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.AnimationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ANIMATION_STARTED", 
    "ASSEMBLING", 
    "CONTINUE_BACK", 
    "CONTINUE_CLAIM_DETAIL", 
    "CONTINUE_DETAIL_INFO", 
    "IDLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array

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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum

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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainScreenState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ASSEMBLING", 
    "MISSIONS", 
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "ANIMATION_STATE", 
    "DETAIL_ID", 
    "OPERATION_ID", 
    "_initialize", 
    "banner", 
    "getActiveOperationId", 
    "getAnimationState", 
    "getBannerType", 
    "getCameraFlightInProgress", 
    "getCampaignName", 
    "getMainScreenState", 
    "getMenuItems", 
    "getMenuItemsType", 
    "getMissionsModelType", 
    "getOperations", 
    "getOperationsType", 
    "getStatusType", 
    "getVehicleType", 
    "missionsModel", 
    "onAdditionalMission", 
    "onBack", 
    "onClaimDetail", 
    "onDetailInfo", 
    "onMission", 
    "onMouseOver3dScene", 
    "onMoveSpace", 
    "onOperationStatusButtonClick", 
    "onSwitchOperation", 
    "onVehiclePreview", 
    "setActiveOperationId", 
    "setAnimationState", 
    "setCameraFlightInProgress", 
    "setCampaignName", 
    "setFreeCamera", 
    "setMainScreenState", 
    "setMenuItems", 
    "setOperations", 
    "showDetailVideo", 
    "showOperationVehicleVideo", 
    "showStylePreview", 
    "showVehicleInHangar", 
    "status", 
    "updateAnimationState", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.banner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getActiveOperationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getAnimationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getBannerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getCameraFlightInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getCampaignName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMainScreenState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMenuItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMenuItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMissionsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getOperations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getOperationsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getStatusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.missionsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setActiveOperationId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setAnimationState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setCameraFlightInProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setCampaignName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setMainScreenState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setMenuItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setOperations

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "changeCategory", 
    "getAllMissions", 
    "getAllMissionsType", 
    "getMissionsCategory", 
    "setAllMissions", 
    "setMissionsCategory"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/missions_state_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.getAllMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/missions_state_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.getAllMissionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/missions_state_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.getMissionsCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/missions_state_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.setAllMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/missions_state_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.setMissionsCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/missions_state_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBannerState", 
    "getEnabled", 
    "getFirstTimeEntrance", 
    "getOperationId", 
    "setBannerState", 
    "setEnabled", 
    "setFirstTimeEntrance", 
    "setOperationId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/new_operation_banner.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getBannerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/new_operation_banner.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/new_operation_banner.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getFirstTimeEntrance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/new_operation_banner.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getOperationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/new_operation_banner.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setBannerState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/new_operation_banner.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/new_operation_banner.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setFirstTimeEntrance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/new_operation_banner.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setOperationId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/new_operation_banner.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "getAdditionalMissions", 
    "getAdditionalMissionsType", 
    "getDeltaFrom", 
    "getDetails", 
    "getDetailsType", 
    "getMaxValue", 
    "getMissions", 
    "getMissionsType", 
    "getOperationId", 
    "getOperationState", 
    "getRewards", 
    "getRewardsType", 
    "getValue", 
    "getVehicleInHangar", 
    "setAdditionalMissions", 
    "setDeltaFrom", 
    "setDetails", 
    "setMaxValue", 
    "setMissions", 
    "setOperationId", 
    "setOperationState", 
    "setRewards", 
    "setValue", 
    "setVehicleInHangar"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getAdditionalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getAdditionalMissionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getDeltaFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getDetailsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getMaxValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getMissionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getOperationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getOperationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getVehicleInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setAdditionalMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setDeltaFrom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setDetails

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setMaxValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setOperationId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setOperationState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setVehicleInHangar

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getCurrentOperationId", 
    "getCurrentOperationName", 
    "getNextOperationName", 
    "getOperationIdToPerform", 
    "getRequiredVehicleLevel", 
    "getStatus", 
    "setCurrentOperationId", 
    "setCurrentOperationName", 
    "setNextOperationName", 
    "setOperationIdToPerform", 
    "setRequiredVehicleLevel", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getCurrentOperationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getCurrentOperationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getNextOperationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getOperationIdToPerform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getRequiredVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setCurrentOperationId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setCurrentOperationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setNextOperationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setOperationIdToPerform

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setRequiredVehicleLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_status_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getActive", 
    "getCompleted", 
    "getOperationIcon", 
    "getOperationId", 
    "getOperationName", 
    "getState", 
    "setActive", 
    "setCompleted", 
    "setOperationIcon", 
    "setOperationId", 
    "setOperationName", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getOperationIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getOperationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getOperationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setOperationIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setOperationId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setOperationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/select_operation_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel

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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getFromWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getInventoryId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getRentLeftBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getRentLeftTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getRentLeftWins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleLongName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleShortName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setFromWotPlus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setInventoryId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setRentLeftBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setRentLeftTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setRentLeftWins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setTags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleLongName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleShortName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel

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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel", 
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

- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.AnimationState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.clear (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.invalidate (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.remove (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.removeValues (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.reserve (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainScreenState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getActiveOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getAnimationState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getBannerType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getCameraFlightInProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getCampaignName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMainScreenState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMenuItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMenuItemsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMissionsModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getOperations (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getOperationsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getStatusType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setActiveOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setAnimationState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setCameraFlightInProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setCampaignName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setMainScreenState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setMenuItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setOperations (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.banner (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.missionsModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.status (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.vehicle (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.getAllMissions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.getAllMissionsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.getMissionsCategory (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.setAllMissions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.setMissionsCategory (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getBannerState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getFirstTimeEntrance (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setBannerState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setFirstTimeEntrance (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getAdditionalMissions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getAdditionalMissionsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getDeltaFrom (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getDetails (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getDetailsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getMaxValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getMissions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getMissionsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getOperationState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getRewards (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getRewardsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getVehicleInHangar (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setAdditionalMissions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setDeltaFrom (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setDetails (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setMaxValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setMissions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setOperationState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setRewards (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setVehicleInHangar (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getCurrentOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getCurrentOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getNextOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getOperationIdToPerform (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getRequiredVehicleLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getStatus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setCurrentOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setCurrentOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setNextOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setOperationIdToPerform (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setRequiredVehicleLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setStatus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getActive (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getCompleted (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getOperationIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setActive (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setCompleted (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setOperationIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getFromWotPlus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getInventoryId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getIsElite (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getRentLeftBattles (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getRentLeftTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getRentLeftWins (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleShortName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setFromWotPlus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setInventoryId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setIsElite (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setRentLeftBattles (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setRentLeftTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setRentLeftWins (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleShortName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:15:17Z | runtime_introspection | Read-only REPL inventory: 200 symbols and 199 relationships.
