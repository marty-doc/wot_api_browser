# gui.impl.lobby.veh_post_progression.post_progression_base_component runtime API

- Module: gui.impl.lobby.veh_post_progression.post_progression_base_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:35Z
- Symbols: 171
- Resources: 0

## Runtime symbols

### gui.impl.lobby.veh_post_progression.post_progression_base_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ACTION_TYPES", 
    "ActionState", 
    "ActionType", 
    "BonusModel", 
    "BonusValueModel", 
    "Event", 
    "EventManager", 
    "ModificationModel", 
    "MultiStepModel", 
    "PostProgressionActionState", 
    "PostProgressionActionTooltip", 
    "PostProgressionAvailability", 
    "PostProgressionBaseComponentView", 
    "PostProgressionCompletion", 
    "PostProgressionGridModel", 
    "R", 
    "RoleCategory", 
    "SingleStepModel", 
    "SlotCategories", 
    "VehicleState", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_ACTION_STATE_MAP", 
    "_ACTION_TOOLTIP_MAP", 
    "_ACTION_TYPE_MAP", 
    "_CATEGORY_MAP", 
    "_NOT_SELECTED_IDX", 
    "_SelectionProvider", 
    "absolute_import", 
    "aggregateKpi", 
    "iteritems", 
    "range", 
    "typing"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ACTION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHANGEABLE", 
    "PERSISTENT", 
    "SELECTABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MODIFICATION", 
    "MODIFICATIONWITHFEATURE", 
    "PAIRMODIFICATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.getLocaleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.getValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.getValuesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.setLocaleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.setValues

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getIsDebuff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getValueKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getValueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setIsDebuff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setValueKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setValueType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.getRoleCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.setRoleCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getModifications", 
    "getModificationsType", 
    "getParentId", 
    "getReceivedIdx", 
    "getSelectedIdx", 
    "setModifications", 
    "setParentId", 
    "setReceivedIdx", 
    "setSelectedIdx"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/multi_step_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getModifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/multi_step_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getModificationsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/multi_step_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getParentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/multi_step_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getReceivedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/multi_step_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/multi_step_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setModifications

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/multi_step_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setParentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/multi_step_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setReceivedIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/multi_step_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setSelectedIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/multi_step_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHANGEABLE", 
    "PERSISTENT", 
    "SELECTABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FEATURE", 
    "MULTIMOD", 
    "ROLESLOT", 
    "SIMPLEMOD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionAvailability

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AVAILABLE", 
    "NOT_EXISTS", 
    "VEH_IN_BATTLE", 
    "VEH_IN_BREAKER", 
    "VEH_IN_FORMATION", 
    "VEH_IN_QUEUE", 
    "VEH_IS_BROKEN", 
    "VEH_IS_RENTED", 
    "VEH_IS_RENT_OVER", 
    "VEH_NOT_ELITE", 
    "VEH_NOT_IN_INVENTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_PostProgressionBaseComponentView__fillChildrenArray", 
    "_PostProgressionBaseComponentView__fillGridModel", 
    "_PostProgressionBaseComponentView__fillModificationsArray", 
    "_PostProgressionBaseComponentView__fillRestrictionsModel", 
    "_PostProgressionBaseComponentView__onMainStepSelectClick", 
    "_PostProgressionBaseComponentView__onMultiStepSelectClick", 
    "_PostProgressionBaseComponentView__onViewRendered", 
    "_PostProgressionBaseComponentView__updateSelection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_eventManager", 
    "_fillBonusesArray", 
    "_fillControlsModel", 
    "_fillModification", 
    "_fillMultiStepModel", 
    "_fillPersistentBonuses", 
    "_fillSingleStepModel", 
    "_finalize", 
    "_initialize", 
    "_notifyCustomState", 
    "_onLoading", 
    "_onMainStepActionClick", 
    "_onMultiStepActionClick", 
    "_parseTooltipEvent", 
    "_removeListeners", 
    "_selectionProvider", 
    "_updateAll", 
    "_updateVehicle", 
    "_updateViewModel", 
    "_vehicle", 
    "onCustomProgressionState", 
    "onViewRendered", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillChildrenArray

- Kind: method
- Signature: (self, childrenArray, childrenIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "childrenArray", 
      "childrenIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillGridModel

- Kind: method
- Signature: (self, grid, postProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "grid", 
      "postProgression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillModificationsArray

- Kind: method
- Signature: (self, modsArray, modifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modsArray", 
      "modifications"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillRestrictionsModel

- Kind: method
- Signature: (self, restrictionsModel, restrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restrictionsModel", 
      "restrictions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMainStepSelectClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMultiStepSelectClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onViewRendered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__updateSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillBonusesArray

- Kind: method
- Signature: (self, bonusesArray, kpiList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusesArray", 
      "kpiList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillControlsModel

- Kind: method
- Signature: (self, model, postProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "postProgression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillModification

- Kind: method
- Signature: (self, modModel, modification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modModel", 
      "modification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillMultiStepModel

- Kind: method
- Signature: (self, stepModel, step, selectedModID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "stepModel", 
      "step", 
      "selectedModID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillPersistentBonuses

- Kind: method
- Signature: (self, bonuses, postProgression, completion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonuses", 
      "postProgression", 
      "completion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillSingleStepModel

- Kind: method
- Signature: (self, stepModel, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepModel", 
      "step"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._notifyCustomState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._onMainStepActionClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._onMultiStepActionClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._parseTooltipEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._updateAll

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._updateVehicle

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._updateViewModel

- Kind: method
- Signature: (self, viewModel, availabilityReason, completion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "viewModel", 
      "availabilityReason", 
      "completion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionCompletion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EMPTY", 
    "FULL", 
    "PARTIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getMainSelectedIdx", 
    "getMainSteps", 
    "getMainStepsType", 
    "getMultiSteps", 
    "getMultiStepsType", 
    "onMainStepActionClick", 
    "onMainStepSelectClick", 
    "onMultiStepActionClick", 
    "onMultiStepSelectClick", 
    "onPrebattleSwitchToggleClick", 
    "setMainSelectedIdx", 
    "setMainSteps", 
    "setMultiSteps"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_grid_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMainSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_grid_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMainSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_grid_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMainStepsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_grid_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMultiSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_grid_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMultiStepsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_grid_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.setMainSelectedIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_grid_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.setMainSteps

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_grid_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.setMultiSteps

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_grid_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.RoleCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FIREPOWER", 
    "MOBILITY", 
    "NONE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getChildrenIds", 
    "getChildrenIdsType", 
    "getIsPrebattleSwitchEnabled", 
    "getIsPrebattleSwitchLocked", 
    "getModificationType", 
    "modification", 
    "setChildrenIds", 
    "setIsPrebattleSwitchEnabled", 
    "setIsPrebattleSwitchLocked"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/single_step_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getChildrenIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/single_step_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getChildrenIdsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/single_step_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getIsPrebattleSwitchEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/single_step_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getIsPrebattleSwitchLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/single_step_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getModificationType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/single_step_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.modification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.setChildrenIds

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/single_step_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.setIsPrebattleSwitchEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/single_step_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.setIsPrebattleSwitchLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/single_step_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SlotCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultFeaturesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultPairsState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultUnlocksState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.addDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.addFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.addUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.clean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "removeUnlocks", 
      "removePairs", 
      "removeFeatures", 
      "removeDisabledSwitches"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.disabledSwitches

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.features

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.getDefaultState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.getPair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.hasFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isResearchedTree

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isUnlocked

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.pairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removeDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removeFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removePair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removeUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.setPair

- Kind: method
- Signature: (self, stepID, pairTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepID", 
      "pairTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toActionCDs

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toBattleActionCDsPack

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toggleSwitchLayout

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component._NOT_SELECTED_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SelectionProvider__invalidateRelations", 
    "_SelectionProvider__mainStepsBorder", 
    "_SelectionProvider__mainStepsSelection", 
    "_SelectionProvider__multiStepsSelection", 
    "_SelectionProvider__postProgression", 
    "getCustomProgressionState", 
    "getSelectedMainSteps", 
    "getSelectedMultiSteps", 
    "mergePostProgression", 
    "selectMainStep", 
    "selectMultiStep", 
    "setPostProgression"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider._SelectionProvider__invalidateRelations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.getCustomProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.getSelectedMainSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.getSelectedMultiSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.mergePostProgression

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.selectMainStep

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepID", 
      "isInternal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.selectMultiStep

- Kind: method
- Signature: (self, stepID, modID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepID", 
      "modID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.setPostProgression

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.aggregateKpi

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "kpiList", 
      "aggregated"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range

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
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.range"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.range"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.range"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.getLocaleName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.getValues (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.getValuesType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.setLocaleName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.setValues (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getIsDebuff (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getValueKey (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getValueType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setIsDebuff (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setValueKey (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setValueType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager.clear (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager.register (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager.hasAnyListener (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.Event — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.Event.clear (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.getRoleCategory (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.setRoleCategory (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.price (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel — INHERITS → gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getModifications (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getModificationsType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getParentId (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getReceivedIdx (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getSelectedIdx (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setModifications (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setParentId (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setReceivedIdx (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setSelectedIdx (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel — INHERITS → gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionTooltip — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionAvailability — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillChildrenArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillGridModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillModificationsArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillRestrictionsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMainStepSelectClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMultiStepSelectClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onViewRendered (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__updateSelection (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._addListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillControlsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillModification (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillMultiStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillPersistentBonuses (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillSingleStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._notifyCustomState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._onMainStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._onMultiStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._parseTooltipEvent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._updateAll (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._updateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionCompletion — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMainSelectedIdx (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMainSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMainStepsType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMultiSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMultiStepsType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.setMainSelectedIdx (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.setMainSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.setMultiSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.RoleCategory — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getChildrenIds (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getChildrenIdsType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getIsPrebattleSwitchEnabled (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getIsPrebattleSwitchLocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getModificationType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.setChildrenIds (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.setIsPrebattleSwitchEnabled (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.setIsPrebattleSwitchLocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.modification (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel — INHERITS → gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.addFeature (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.addUnlock (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.clean (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.getDefaultState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.getPair (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.hasFeature (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isEmpty (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isUnlocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removeFeature (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removePair (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removeUnlock (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.setPair (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toActionCDs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toRawData (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.features (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.pairs (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.unlocks (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewFlags — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider._SelectionProvider__invalidateRelations (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.getCustomProgressionState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.getSelectedMainSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.getSelectedMultiSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.mergePostProgression (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.selectMainStep (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.selectMultiStep (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.setPostProgression (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.range._newrange__getitem_slice (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.range.count (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_base_component.range.index (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.range.start (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.range.step (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_base_component.range.stop (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:35Z | runtime_introspection | Read-only REPL inventory: 171 symbols and 169 relationships.
