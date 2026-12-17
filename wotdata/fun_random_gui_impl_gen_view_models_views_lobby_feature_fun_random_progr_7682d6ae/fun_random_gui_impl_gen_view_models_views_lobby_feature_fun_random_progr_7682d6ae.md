# fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model runtime API

- Module: fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:40Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FunRandomInfiniteProgressionCondition", 
    "FunRandomProgressionCondition", 
    "FunRandomProgressionQuestsModel", 
    "FunRandomProgressionState", 
    "ViewModel"
  ]
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getCompleteCount", 
    "getPrevCompleteCount", 
    "setCompleteCount", 
    "setPrevCompleteCount"
  ], 
  "bases": [
    "fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_progression_condition.FunRandomProgressionCondition"
  ]
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_infinite_progression_condition.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition.getCompleteCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_infinite_progression_condition.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition.getPrevCompleteCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_infinite_progression_condition.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition.setCompleteCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_infinite_progression_condition.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition.setPrevCompleteCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_infinite_progression_condition.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getConditionIcon", 
    "getConditions", 
    "getConditionsType", 
    "getCurrentPoints", 
    "getMaximumPoints", 
    "getPrevPoints", 
    "getStatusTimer", 
    "getText", 
    "getTitle", 
    "setConditionIcon", 
    "setConditions", 
    "setCurrentPoints", 
    "setMaximumPoints", 
    "setPrevPoints", 
    "setStatusTimer", 
    "setText", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getConditionIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getConditionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getMaximumPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getStatusTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setConditionIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setConditions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setCurrentPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setMaximumPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setPrevPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setStatusTimer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_condition.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "condition", 
    "getAssetsPointer", 
    "getConditionType", 
    "getInfiniteConditionType", 
    "getStateType", 
    "infiniteCondition", 
    "onMarkAsViewed", 
    "onMissionClick", 
    "setAssetsPointer", 
    "state"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/fun_random_progression_quests_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.condition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel"
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.getAssetsPointer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/fun_random_progression_quests_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.getConditionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/fun_random_progression_quests_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.getInfiniteConditionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/fun_random_progression_quests_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.getStateType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/fun_random_progression_quests_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.infiniteCondition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel"
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.setAssetsPointer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/fun_random_progression_quests_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel"
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCurrentStage", 
    "getMaximumStage", 
    "getStatus", 
    "getStatusTimer", 
    "setCurrentStage", 
    "setMaximumStage", 
    "setStatus", 
    "setStatusTimer"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_state.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.getCurrentStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_state.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.getMaximumStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_state.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_state.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.getStatusTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_state.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.setCurrentStage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_state.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.setMaximumStage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_state.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_state.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.setStatusTimer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_progression_state.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel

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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

### fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel", 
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

- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition._initialize (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition.getCompleteCount (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition.getPrevCompleteCount (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition.setCompleteCount (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition.setPrevCompleteCount (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomInfiniteProgressionCondition — INHERITS → fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_progression_condition.FunRandomProgressionCondition (Runtime class __bases__)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition._initialize (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getConditionIcon (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getConditions (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getConditionsType (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getCurrentPoints (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getMaximumPoints (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getPrevPoints (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getStatusTimer (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getText (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.getTitle (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setConditionIcon (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setConditions (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setCurrentPoints (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setMaximumPoints (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setPrevPoints (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setStatusTimer (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setText (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition.setTitle (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionCondition — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.getConditionType (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.getInfiniteConditionType (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.getStateType (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.setAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel — DECLARES_PROPERTY → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.condition (Runtime property descriptor)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel — DECLARES_PROPERTY → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.infiniteCondition (Runtime property descriptor)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel — DECLARES_PROPERTY → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel.state (Runtime property descriptor)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionQuestsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState._initialize (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.getCurrentStage (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.getMaximumStage (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.getStatus (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.getStatusTimer (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.setCurrentStage (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.setMaximumStage (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.setStatus (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState.setStatusTimer (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.FunRandomProgressionState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addArrayProperty (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addBoolProperty (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addCommand (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addMapProperty (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addNumberProperty (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addProperty (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addRealProperty (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addResourceProperty (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addStringProperty (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._addViewProperty (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getArray (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getBool (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getMap (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getNumber (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getReal (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getResource (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getString (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getValue (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getView (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._getViewModel (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setArray (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setBool (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setMap (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setNumber (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setReal (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setResource (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setString (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setValue (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setView (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel._setViewModel (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel.commit (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel.hold (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel.rollback (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel.transaction (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.fun_random_progression_quests_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:40Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 83 relationships.
