# tutorial.data.conditions runtime API

- Module: tutorial.data.conditions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:45Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### tutorial.data.conditions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ActiveCondition", 
    "CONDITION_STATE", 
    "CONDITION_TYPE", 
    "ClassCondition", 
    "CompareCondition", 
    "ComplexConditionAnd", 
    "ComplexConditionOr", 
    "ComponentOnSceneCondition", 
    "Condition", 
    "Conditions", 
    "ConnectedItemCondition", 
    "CurrentSceneCondition", 
    "EffectTriggeredCondition", 
    "FlagCondition", 
    "GameItemRelateStateCondition", 
    "GameItemSimpleStateCondition", 
    "GlobalFlagCondition", 
    "HasID", 
    "ServiceCondition", 
    "VarCompareCondition", 
    "VarDefinedCondition", 
    "ViewPresentCondition", 
    "WindowOnSceneCondition", 
    "_ComplexCondition", 
    "_StateValue", 
    "absolute_import", 
    "functools"
  ]
}

### tutorial.data.conditions.ActiveCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.Condition"
  ]
}

### tutorial.data.conditions.CONDITION_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVE", 
    "CREW_HAS_ANY_SKILL", 
    "EQUALS", 
    "GAME_ITEM_RELATE_STATE", 
    "GAME_ITEM_SIMPLE_STATE", 
    "HAS_OPTIONAL_DEVICES", 
    "HAS_REGULAR_CONSUMABLES", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LEVEL", 
    "MAY_INSTALL", 
    "MONEY_ENOUGH", 
    "PREMIUM", 
    "RANGE", 
    "SELECTED", 
    "UNDEFINED", 
    "UNLOCKED", 
    "XP_ENOUGH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.conditions.CONDITION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BASE_RANGE", 
    "CLASS_CONDITION", 
    "COMPLEX", 
    "COMPONENT_ON_SCENE", 
    "CONDITION_AND", 
    "CONDITION_OR", 
    "CONNECTED_ITEM", 
    "CURRENT_SCENE", 
    "EFFECT_TRIGGERED", 
    "FIRST_CUSTOM", 
    "FLAG", 
    "GAME_ITEM_RELATE_STATE", 
    "GAME_ITEM_SIMPLE_STATE", 
    "GLOBAL_FLAG", 
    "SERVICE", 
    "VAR_COMPARE", 
    "VAR_DEFINED", 
    "VIEW_PRESENT", 
    "WINDOW_ON_SCENE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.conditions.ClassCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getArguments", 
    "getConditionClass"
  ], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.ClassCondition.getArguments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.ClassCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.ClassCondition.getConditionClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.ClassCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.CompareCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getCompareID"
  ], 
  "bases": [
    "tutorial.data.conditions.Condition"
  ]
}

### tutorial.data.conditions.CompareCondition.getCompareID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.CompareCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.ComplexConditionAnd

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions._ComplexCondition"
  ]
}

### tutorial.data.conditions.ComplexConditionOr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions._ComplexCondition"
  ]
}

### tutorial.data.conditions.ComponentOnSceneCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.Condition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBaseState", 
    "isNegativeState", 
    "isPositiveState"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.conditions.Condition.getBaseState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.Condition.isNegativeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.Condition.isPositiveState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.Conditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Conditions__unwrapComplexConditions", 
    "appendEitherBlock", 
    "clear", 
    "eitherBlocks", 
    "getUnwrappedConditions"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### tutorial.data.conditions.Conditions._Conditions__unwrapComplexConditions

- Kind: method
- Signature: (conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.Conditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "conditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.Conditions.appendEitherBlock

- Kind: method
- Signature: (self, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.Conditions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.Conditions.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.Conditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.Conditions.eitherBlocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.Conditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.Conditions.getUnwrappedConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.Conditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.ConnectedItemCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isShown"
  ], 
  "bases": [
    "tutorial.data.conditions.Condition"
  ]
}

### tutorial.data.conditions.ConnectedItemCondition.isShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.ConnectedItemCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.CurrentSceneCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.EffectTriggeredCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.FlagCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.GameItemRelateStateCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getOtherIDs"
  ], 
  "bases": [
    "tutorial.data.conditions.Condition"
  ]
}

### tutorial.data.conditions.GameItemRelateStateCondition.getOtherIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.GameItemRelateStateCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.GameItemSimpleStateCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.Condition"
  ]
}

### tutorial.data.conditions.GlobalFlagCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.HasID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getID", 
    "getType", 
    "setID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasID"
  ]
}

### tutorial.data.conditions.HasID.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.HasID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.HasID.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.HasID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.HasID.setID

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.HasID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.ServiceCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getServiceClass"
  ], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.ServiceCondition.getServiceClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.ServiceCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.VarCompareCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.CompareCondition"
  ]
}

### tutorial.data.conditions.VarDefinedCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.ViewPresentCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getLayer", 
    "getViewAlias"
  ], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.ViewPresentCondition.getLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.ViewPresentCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.ViewPresentCondition.getViewAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions.ViewPresentCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions.WindowOnSceneCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions._ComplexCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getConditionList"
  ], 
  "bases": [
    "tutorial.data.conditions.Condition"
  ]
}

### tutorial.data.conditions._ComplexCondition.getConditionList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.conditions._ComplexCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/conditions.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.conditions._StateValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "base", 
    "negative", 
    "positive", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.conditions._StateValue.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.conditions._StateValue"
}

### tutorial.data.conditions._StateValue.negative

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.conditions._StateValue"
}

### tutorial.data.conditions._StateValue.positive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.conditions._StateValue"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.data.conditions.ActiveCondition — INHERITS → tutorial.data.conditions.Condition (Runtime class __bases__)
- tutorial.data.conditions.CONDITION_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.data.conditions.CONDITION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.data.conditions.ClassCondition — DECLARES_METHOD → tutorial.data.conditions.ClassCondition.getArguments (Runtime class dictionary)
- tutorial.data.conditions.ClassCondition — DECLARES_METHOD → tutorial.data.conditions.ClassCondition.getConditionClass (Runtime class dictionary)
- tutorial.data.conditions.ClassCondition — INHERITS → tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.CompareCondition — DECLARES_METHOD → tutorial.data.conditions.CompareCondition.getCompareID (Runtime class dictionary)
- tutorial.data.conditions.CompareCondition — INHERITS → tutorial.data.conditions.Condition (Runtime class __bases__)
- tutorial.data.conditions.ComplexConditionAnd — INHERITS → tutorial.data.conditions._ComplexCondition (Runtime class __bases__)
- tutorial.data.conditions.ComplexConditionOr — INHERITS → tutorial.data.conditions._ComplexCondition (Runtime class __bases__)
- tutorial.data.conditions.ComponentOnSceneCondition — INHERITS → tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.Conditions — DECLARES_METHOD → tutorial.data.conditions.Conditions._Conditions__unwrapComplexConditions (Runtime class dictionary)
- tutorial.data.conditions.Conditions — DECLARES_METHOD → tutorial.data.conditions.Conditions.appendEitherBlock (Runtime class dictionary)
- tutorial.data.conditions.Conditions — DECLARES_METHOD → tutorial.data.conditions.Conditions.clear (Runtime class dictionary)
- tutorial.data.conditions.Conditions — DECLARES_METHOD → tutorial.data.conditions.Conditions.eitherBlocks (Runtime class dictionary)
- tutorial.data.conditions.Conditions — DECLARES_METHOD → tutorial.data.conditions.Conditions.getUnwrappedConditions (Runtime class dictionary)
- tutorial.data.conditions.Conditions — INHERITS → __builtin__.list (Runtime class __bases__)
- tutorial.data.conditions.Condition — DECLARES_METHOD → tutorial.data.conditions.Condition.getBaseState (Runtime class dictionary)
- tutorial.data.conditions.Condition — DECLARES_METHOD → tutorial.data.conditions.Condition.isNegativeState (Runtime class dictionary)
- tutorial.data.conditions.Condition — DECLARES_METHOD → tutorial.data.conditions.Condition.isPositiveState (Runtime class dictionary)
- tutorial.data.conditions.Condition — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.conditions.ConnectedItemCondition — DECLARES_METHOD → tutorial.data.conditions.ConnectedItemCondition.isShown (Runtime class dictionary)
- tutorial.data.conditions.ConnectedItemCondition — INHERITS → tutorial.data.conditions.Condition (Runtime class __bases__)
- tutorial.data.conditions.CurrentSceneCondition — INHERITS → tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.EffectTriggeredCondition — INHERITS → tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.FlagCondition — INHERITS → tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.GameItemRelateStateCondition — DECLARES_METHOD → tutorial.data.conditions.GameItemRelateStateCondition.getOtherIDs (Runtime class dictionary)
- tutorial.data.conditions.GameItemRelateStateCondition — INHERITS → tutorial.data.conditions.Condition (Runtime class __bases__)
- tutorial.data.conditions.GameItemSimpleStateCondition — INHERITS → tutorial.data.conditions.Condition (Runtime class __bases__)
- tutorial.data.conditions.GlobalFlagCondition — INHERITS → tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.HasID — DECLARES_METHOD → tutorial.data.conditions.HasID.getID (Runtime class dictionary)
- tutorial.data.conditions.HasID — DECLARES_METHOD → tutorial.data.conditions.HasID.getType (Runtime class dictionary)
- tutorial.data.conditions.HasID — DECLARES_METHOD → tutorial.data.conditions.HasID.setID (Runtime class dictionary)
- tutorial.data.conditions.HasID — INHERITS → tutorial.data.has_id.IHasID (Runtime class __bases__)
- tutorial.data.conditions.ServiceCondition — DECLARES_METHOD → tutorial.data.conditions.ServiceCondition.getServiceClass (Runtime class dictionary)
- tutorial.data.conditions.ServiceCondition — INHERITS → tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.VarCompareCondition — INHERITS → tutorial.data.conditions.CompareCondition (Runtime class __bases__)
- tutorial.data.conditions.VarDefinedCondition — INHERITS → tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.ViewPresentCondition — DECLARES_METHOD → tutorial.data.conditions.ViewPresentCondition.getLayer (Runtime class dictionary)
- tutorial.data.conditions.ViewPresentCondition — DECLARES_METHOD → tutorial.data.conditions.ViewPresentCondition.getViewAlias (Runtime class dictionary)
- tutorial.data.conditions.ViewPresentCondition — INHERITS → tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.WindowOnSceneCondition — INHERITS → tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions._ComplexCondition — DECLARES_METHOD → tutorial.data.conditions._ComplexCondition.getConditionList (Runtime class dictionary)
- tutorial.data.conditions._ComplexCondition — INHERITS → tutorial.data.conditions.Condition (Runtime class __bases__)
- tutorial.data.conditions._StateValue — DECLARES_PROPERTY → tutorial.data.conditions._StateValue.base (Runtime property descriptor)
- tutorial.data.conditions._StateValue — DECLARES_PROPERTY → tutorial.data.conditions._StateValue.negative (Runtime property descriptor)
- tutorial.data.conditions._StateValue — DECLARES_PROPERTY → tutorial.data.conditions._StateValue.positive (Runtime property descriptor)
- tutorial.data.conditions._StateValue — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.data.conditions — IMPORTS → functools (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:45Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 49 relationships.
