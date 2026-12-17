# gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:17:02Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Enum", 
    "PersonalMissionsModel", 
    "State", 
    "ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.Enum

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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.Enum", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "getAllOperationsCompleted", 
    "getCampaignName", 
    "getCurrentOperationId", 
    "getCurrentOperationName", 
    "getCurrentProgress", 
    "getDetailId", 
    "getNextOperationId", 
    "getNextOperationName", 
    "getPreviousProgress", 
    "getStageNumber", 
    "getState", 
    "getTotalProgress", 
    "getVehicleName", 
    "goToCampaigns", 
    "goToOperation", 
    "setAllOperationsCompleted", 
    "setCampaignName", 
    "setCurrentOperationId", 
    "setCurrentOperationName", 
    "setCurrentProgress", 
    "setDetailId", 
    "setNextOperationId", 
    "setNextOperationName", 
    "setPreviousProgress", 
    "setStageNumber", 
    "setState", 
    "setTotalProgress", 
    "setVehicleName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getAllOperationsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getCampaignName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getCurrentOperationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getCurrentOperationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getDetailId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getNextOperationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getNextOperationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getPreviousProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getStageNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getTotalProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setAllOperationsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setCampaignName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setCurrentOperationId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setCurrentOperationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setDetailId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setNextOperationId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setNextOperationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setPreviousProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setStageNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setTotalProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/personal_missions_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMPAIGN_NOT_ACTIVATED", 
    "COMPLETED", 
    "COMPLETED_WITH_HONORS", 
    "IN_PROGRESS", 
    "IN_PROGRESS_FOR_HONORS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel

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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel", 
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

- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.Enum — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getAllOperationsCompleted (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getCampaignName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getCurrentOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getCurrentOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getDetailId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getNextOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getNextOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getPreviousProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getStageNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getTotalProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.getVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setAllOperationsCompleted (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setCampaignName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setCurrentOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setCurrentOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setDetailId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setNextOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setNextOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setPreviousProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setStageNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setTotalProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel.setVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.PersonalMissionsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.State — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.personal_missions_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:17:02Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 69 relationships.
