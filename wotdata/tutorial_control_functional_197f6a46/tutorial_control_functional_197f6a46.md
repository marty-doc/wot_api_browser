# tutorial.control.functional runtime API

- Module: tutorial.control.functional
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:42Z
- Symbols: 197
- Resources: 0

## Runtime symbols

### tutorial.control.functional

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "CONDITION_TYPE", 
    "Event", 
    "FunctionalActivateEffect", 
    "FunctionalChapterContext", 
    "FunctionalClassCondition", 
    "FunctionalClearScene", 
    "FunctionalCloseViewEffect", 
    "FunctionalComplexConditionAnd", 
    "FunctionalComplexConditionOr", 
    "FunctionalComponentOnSceneCondition", 
    "FunctionalCondition", 
    "FunctionalConditions", 
    "FunctionalConnectedItemCondition", 
    "FunctionalCurrentSceneCondition", 
    "FunctionalDeactivateEffect", 
    "FunctionalEffect", 
    "FunctionalEffectTriggeredCondition", 
    "FunctionalEffectsGroup", 
    "FunctionalFlagCondition", 
    "FunctionalGameItemRelateStateCondition", 
    "FunctionalGameItemSimpleStateCondition", 
    "FunctionalGlobalActivateEffect", 
    "FunctionalGlobalDeactivateEffect", 
    "FunctionalGlobalFlagCondition", 
    "FunctionalGuiCommandEffect", 
    "FunctionalPlayAnimationEffect", 
    "FunctionalPlaySoundEffect", 
    "FunctionalRefuseTrainingEffect", 
    "FunctionalRemoveAction", 
    "FunctionalRunTriggerEffect", 
    "FunctionalScene", 
    "FunctionalSelectVehicleByCDEffect", 
    "FunctionalServiceCondition", 
    "FunctionalSetAction", 
    "FunctionalSetAllowedToFightEffect", 
    "FunctionalSetGuiItemCriteria", 
    "FunctionalSetGuiItemPropertiesEffect", 
    "FunctionalSetGuiItemViewCriteria", 
    "FunctionalSetVarAction", 
    "FunctionalShowDialogEffect", 
    "FunctionalShowWindowEffect", 
    "FunctionalVarCompareCondition", 
    "FunctionalVarDefinedCondition", 
    "FunctionalVarSet", 
    "FunctionalViewPresentCondition", 
    "FunctionalWindowOnSceneCondition", 
    "GUI_EFFECT_NAME", 
    "GlobalStorage", 
    "GoToSceneEffect", 
    "IItemsCache", 
    "ISettingsCore", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "POP_UP_CRITERIA", 
    "TutorialProxyHolder", 
    "_SUPPORTED_CONDITIONS", 
    "_areAllConditionsOk", 
    "_var_search", 
    "absolute_import", 
    "chapter", 
    "dependency", 
    "g_currentVehicle", 
    "game_vars", 
    "lfilter", 
    "prebattleControl", 
    "re"
  ]
}

### tutorial.control.functional.CONDITION_TYPE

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

### tutorial.control.functional.FunctionalActivateEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalActivateEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalActivateEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalChapterContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_updateGlobalRuntimeEffects", 
    "clear", 
    "getAction", 
    "invalidate", 
    "isAllowedToFight", 
    "onItemLost", 
    "onStartLongEffect", 
    "removeAction", 
    "setAction", 
    "setAllowedToFight", 
    "updatePostScene", 
    "updatePreScene"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.functional.FunctionalChapterContext._updateGlobalRuntimeEffects

- Kind: method
- Signature: (self, isPostScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPostScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalChapterContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalChapterContext.getAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalChapterContext.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalChapterContext.isAllowedToFight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalChapterContext.onItemLost

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalChapterContext.onStartLongEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalChapterContext.removeAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalChapterContext.setAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalChapterContext.setAllowedToFight

- Kind: method
- Signature: (self, allowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "allowed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalChapterContext.updatePostScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalChapterContext.updatePreScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalClassCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalClassCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalClassCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalClearScene

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalClearScene.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalClearScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalCloseViewEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalCloseViewEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalCloseViewEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalComplexConditionAnd

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalComplexConditionAnd.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalComplexConditionAnd", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalComplexConditionOr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalComplexConditionOr.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalComplexConditionOr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalComponentOnSceneCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalComponentOnSceneCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalComponentOnSceneCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.functional.FunctionalCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "allConditionsOk", 
    "evaluateWithAND", 
    "evaluateWithOR", 
    "isConditionActive"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.functional.FunctionalConditions.allConditionsOk

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalConditions.evaluateWithAND

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalConditions.evaluateWithOR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalConditions.isConditionActive

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalConditions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalConnectedItemCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FunctionalConnectedItemCondition__settingsCore", 
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalConnectedItemCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalConnectedItemCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalCurrentSceneCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalCurrentSceneCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalCurrentSceneCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalDeactivateEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalDeactivateEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalDeactivateEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getEffect", 
    "getTarget", 
    "getTargetID", 
    "isAllConditionsOK", 
    "isGlobal", 
    "isInstantaneous", 
    "isStillRunning", 
    "setGlobal", 
    "stop", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.functional.FunctionalEffect.getEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalEffect.getTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalEffect.getTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalEffect.isAllConditionsOK

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalEffect.isGlobal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalEffect.isInstantaneous

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalEffect.isStillRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalEffect.setGlobal

- Kind: method
- Signature: (self, isGlobal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isGlobal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalEffect.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalEffectTriggeredCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalEffectTriggeredCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalEffectTriggeredCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalEffectsGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalEffectsGroup.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalEffectsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalFlagCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalFlagCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalFlagCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalGameItemRelateStateCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalGameItemRelateStateCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalGameItemRelateStateCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalGameItemSimpleStateCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalGameItemSimpleStateCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalGameItemSimpleStateCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalGlobalActivateEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalGlobalActivateEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalGlobalActivateEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalGlobalDeactivateEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalGlobalDeactivateEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalGlobalDeactivateEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalGlobalFlagCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalGlobalFlagCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalGlobalFlagCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalGuiCommandEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalGuiCommandEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalGuiCommandEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalPlayAnimationEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_args", 
    "isInstantaneous", 
    "isStillRunning", 
    "stop", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalPlayAnimationEffect._args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.FunctionalPlayAnimationEffect"
}

### tutorial.control.functional.FunctionalPlayAnimationEffect.isInstantaneous

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalPlayAnimationEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalPlayAnimationEffect.isStillRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalPlayAnimationEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalPlayAnimationEffect.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalPlayAnimationEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalPlayAnimationEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalPlayAnimationEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalPlaySoundEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "itemsCache", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalPlaySoundEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalPlaySoundEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalRefuseTrainingEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isInstantaneous", 
    "isStillRunning", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalRefuseTrainingEffect.isInstantaneous

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalRefuseTrainingEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalRefuseTrainingEffect.isStillRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalRefuseTrainingEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalRefuseTrainingEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalRefuseTrainingEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalRemoveAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalRemoveAction.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalRemoveAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalRunTriggerEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getTarget", 
    "isInstantaneous", 
    "isStillRunning", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalRunTriggerEffect.getTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalRunTriggerEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalRunTriggerEffect.isInstantaneous

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalRunTriggerEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalRunTriggerEffect.isStillRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalRunTriggerEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalRunTriggerEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalRunTriggerEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalScene

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_updateScene", 
    "addItemOnScene", 
    "enter", 
    "getAction", 
    "invalidate", 
    "leave", 
    "reload", 
    "removeAction", 
    "removeItemFromScene", 
    "setAction", 
    "setActions", 
    "update"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.functional.FunctionalScene._updateScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalScene.addItemOnScene

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalScene.enter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalScene.getAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalScene.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalScene.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalScene.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalScene.removeAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalScene.removeItemFromScene

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalScene.setAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalScene.setActions

- Kind: method
- Signature: (self, actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalScene.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalSelectVehicleByCDEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_FunctionalSelectVehicleByCDEffect__doTrigger", 
    "isInstantaneous", 
    "isStillRunning", 
    "itemsCache", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalSelectVehicleByCDEffect._FunctionalSelectVehicleByCDEffect__doTrigger

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalSelectVehicleByCDEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalSelectVehicleByCDEffect.isInstantaneous

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalSelectVehicleByCDEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalSelectVehicleByCDEffect.isStillRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalSelectVehicleByCDEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalSelectVehicleByCDEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalSelectVehicleByCDEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalServiceCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalServiceCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalServiceCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalSetAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalSetAction.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalSetAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalSetAllowedToFightEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalSetAllowedToFightEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalSetAllowedToFightEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalSetGuiItemCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_playEffect", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalSetGuiItemCriteria._playEffect

- Kind: method
- Signature: (self, criteria, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalSetGuiItemCriteria", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalSetGuiItemCriteria.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalSetGuiItemCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalSetGuiItemPropertiesEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalSetGuiItemPropertiesEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalSetGuiItemPropertiesEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalSetGuiItemViewCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_playEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalSetGuiItemCriteria"
  ]
}

### tutorial.control.functional.FunctionalSetGuiItemViewCriteria._playEffect

- Kind: method
- Signature: (self, criteria, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalSetGuiItemViewCriteria", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalSetVarAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalSetVarAction.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalSetVarAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalShowDialogEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isInstantaneous", 
    "isStillRunning", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalShowDialogEffect.isInstantaneous

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalShowDialogEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalShowDialogEffect.isStillRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalShowDialogEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalShowDialogEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalShowDialogEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalShowWindowEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_setActions", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalShowWindowEffect._setActions

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalShowWindowEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalShowWindowEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalShowWindowEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalVarCompareCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalVarCompareCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalVarCompareCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalVarDefinedCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalVarDefinedCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalVarDefinedCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalVarSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFirstActual"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.functional.FunctionalVarSet.getFirstActual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalVarSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalViewPresentCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalViewPresentCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalViewPresentCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.FunctionalWindowOnSceneCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalWindowOnSceneCondition.isConditionOk

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.FunctionalWindowOnSceneCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.GUI_EFFECT_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PLAY_ANIMATION", 
    "SET_CRITERIA", 
    "SET_ITEM_PROPS", 
    "SET_TRIGGER", 
    "SET_VIEW_CRITERIA", 
    "SHOW_DIALOG", 
    "SHOW_HINT", 
    "SHOW_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.functional.GlobalStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_GlobalStorage__default", 
    "_GlobalStorage__storage", 
    "all", 
    "attribute", 
    "clearFlags", 
    "getValue", 
    "onSetValue", 
    "setFlags", 
    "setValue", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.functional.GlobalStorage.all

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.GlobalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.GlobalStorage.clearFlags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.GlobalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.GlobalStorage.getValue

- Kind: method
- Signature: (cls, attribute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.GlobalStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "attribute"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.GlobalStorage.setFlags

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.GlobalStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.GlobalStorage.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.GlobalStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "attribute", 
      "value", 
      "showImmediately"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.GlobalStorage.value

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.GlobalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.GoToSceneEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.GoToSceneEffect.triggerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.GoToSceneEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 1031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### tutorial.control.functional.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.IItemsCache"
}

### tutorial.control.functional.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.IItemsCache"
}

### tutorial.control.functional.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.IItemsCache"
}

### tutorial.control.functional.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.functional.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

### tutorial.control.functional.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

### tutorial.control.functional.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

### tutorial.control.functional.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

### tutorial.control.functional.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

### tutorial.control.functional.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.functional.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.LOG_DEBUG

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/logger.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.control.functional.LOG_ERROR

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/logger.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.control.functional.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.functional.TutorialProxyHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_bonuses", 
    "_cache", 
    "_ctrlFactory", 
    "_data", 
    "_descriptor", 
    "_funcChapterCtx", 
    "_funcScene", 
    "_gui", 
    "_sound", 
    "_tutorial"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.functional.TutorialProxyHolder._bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._ctrlFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._funcChapterCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._funcScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._sound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional._areAllConditionsOk

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/functional.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.functional.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### tutorial.control.functional.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "filter(function or None, iterable) -> list, string or tuple\n\nReturn a sequence yielding those items of iterable for which function(item)\nis true. If function is None, return the items that are true.\nIf iterable is a string or a tuple, the result also has that type; otherwise\nit is always a list.", 
    "kind": "native_callable"
  }
}

### tutorial.control.functional.prebattleControl

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.control.functional.CONDITION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.FunctionalActivateEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalActivateEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalActivateEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalChapterContext — DECLARES_METHOD → tutorial.control.functional.FunctionalChapterContext._updateGlobalRuntimeEffects (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext — DECLARES_METHOD → tutorial.control.functional.FunctionalChapterContext.clear (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext — DECLARES_METHOD → tutorial.control.functional.FunctionalChapterContext.getAction (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext — DECLARES_METHOD → tutorial.control.functional.FunctionalChapterContext.invalidate (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext — DECLARES_METHOD → tutorial.control.functional.FunctionalChapterContext.isAllowedToFight (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext — DECLARES_METHOD → tutorial.control.functional.FunctionalChapterContext.onItemLost (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext — DECLARES_METHOD → tutorial.control.functional.FunctionalChapterContext.onStartLongEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext — DECLARES_METHOD → tutorial.control.functional.FunctionalChapterContext.removeAction (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext — DECLARES_METHOD → tutorial.control.functional.FunctionalChapterContext.setAction (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext — DECLARES_METHOD → tutorial.control.functional.FunctionalChapterContext.setAllowedToFight (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext — DECLARES_METHOD → tutorial.control.functional.FunctionalChapterContext.updatePostScene (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext — DECLARES_METHOD → tutorial.control.functional.FunctionalChapterContext.updatePreScene (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext — INHERITS → tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.functional.FunctionalClassCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalClassCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalClassCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalClearScene — DECLARES_METHOD → tutorial.control.functional.FunctionalClearScene.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalClearScene — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalCloseViewEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalCloseViewEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalCloseViewEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalComplexConditionAnd — DECLARES_METHOD → tutorial.control.functional.FunctionalComplexConditionAnd.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalComplexConditionAnd — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalComplexConditionOr — DECLARES_METHOD → tutorial.control.functional.FunctionalComplexConditionOr.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalComplexConditionOr — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalComponentOnSceneCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalComponentOnSceneCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalComponentOnSceneCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalConditions — DECLARES_METHOD → tutorial.control.functional.FunctionalConditions.allConditionsOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalConditions — DECLARES_METHOD → tutorial.control.functional.FunctionalConditions.evaluateWithAND (Runtime class dictionary)
- tutorial.control.functional.FunctionalConditions — DECLARES_METHOD → tutorial.control.functional.FunctionalConditions.evaluateWithOR (Runtime class dictionary)
- tutorial.control.functional.FunctionalConditions — DECLARES_METHOD → tutorial.control.functional.FunctionalConditions.isConditionActive (Runtime class dictionary)
- tutorial.control.functional.FunctionalConditions — INHERITS → tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.functional.FunctionalCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalCondition — INHERITS → tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.functional.FunctionalConnectedItemCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalConnectedItemCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalConnectedItemCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalCurrentSceneCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalCurrentSceneCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalCurrentSceneCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalDeactivateEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalDeactivateEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalDeactivateEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalEffectTriggeredCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalEffectTriggeredCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffectTriggeredCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalEffectsGroup — DECLARES_METHOD → tutorial.control.functional.FunctionalEffectsGroup.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffectsGroup — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalEffect.getEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalEffect.getTarget (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalEffect.getTargetID (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalEffect.isAllConditionsOK (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalEffect.isGlobal (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalEffect.isInstantaneous (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalEffect.isStillRunning (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalEffect.setGlobal (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalEffect.stop (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect — INHERITS → tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.functional.FunctionalFlagCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalFlagCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalFlagCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalGameItemRelateStateCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalGameItemRelateStateCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalGameItemRelateStateCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalGameItemSimpleStateCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalGameItemSimpleStateCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalGameItemSimpleStateCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalGlobalActivateEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalGlobalActivateEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalGlobalActivateEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalGlobalDeactivateEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalGlobalDeactivateEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalGlobalDeactivateEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalGlobalFlagCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalGlobalFlagCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalGlobalFlagCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalGuiCommandEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalGuiCommandEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalGuiCommandEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalPlayAnimationEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalPlayAnimationEffect.isInstantaneous (Runtime class dictionary)
- tutorial.control.functional.FunctionalPlayAnimationEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalPlayAnimationEffect.isStillRunning (Runtime class dictionary)
- tutorial.control.functional.FunctionalPlayAnimationEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalPlayAnimationEffect.stop (Runtime class dictionary)
- tutorial.control.functional.FunctionalPlayAnimationEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalPlayAnimationEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalPlayAnimationEffect — DECLARES_PROPERTY → tutorial.control.functional.FunctionalPlayAnimationEffect._args (Runtime property descriptor)
- tutorial.control.functional.FunctionalPlayAnimationEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalPlaySoundEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalPlaySoundEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalPlaySoundEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalRefuseTrainingEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalRefuseTrainingEffect.isInstantaneous (Runtime class dictionary)
- tutorial.control.functional.FunctionalRefuseTrainingEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalRefuseTrainingEffect.isStillRunning (Runtime class dictionary)
- tutorial.control.functional.FunctionalRefuseTrainingEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalRefuseTrainingEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalRefuseTrainingEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalRemoveAction — DECLARES_METHOD → tutorial.control.functional.FunctionalRemoveAction.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalRemoveAction — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalRunTriggerEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalRunTriggerEffect.getTarget (Runtime class dictionary)
- tutorial.control.functional.FunctionalRunTriggerEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalRunTriggerEffect.isInstantaneous (Runtime class dictionary)
- tutorial.control.functional.FunctionalRunTriggerEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalRunTriggerEffect.isStillRunning (Runtime class dictionary)
- tutorial.control.functional.FunctionalRunTriggerEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalRunTriggerEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalRunTriggerEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalScene — DECLARES_METHOD → tutorial.control.functional.FunctionalScene._updateScene (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene — DECLARES_METHOD → tutorial.control.functional.FunctionalScene.addItemOnScene (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene — DECLARES_METHOD → tutorial.control.functional.FunctionalScene.enter (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene — DECLARES_METHOD → tutorial.control.functional.FunctionalScene.getAction (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene — DECLARES_METHOD → tutorial.control.functional.FunctionalScene.invalidate (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene — DECLARES_METHOD → tutorial.control.functional.FunctionalScene.leave (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene — DECLARES_METHOD → tutorial.control.functional.FunctionalScene.reload (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene — DECLARES_METHOD → tutorial.control.functional.FunctionalScene.removeAction (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene — DECLARES_METHOD → tutorial.control.functional.FunctionalScene.removeItemFromScene (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene — DECLARES_METHOD → tutorial.control.functional.FunctionalScene.setAction (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene — DECLARES_METHOD → tutorial.control.functional.FunctionalScene.setActions (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene — DECLARES_METHOD → tutorial.control.functional.FunctionalScene.update (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene — INHERITS → tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.functional.FunctionalSelectVehicleByCDEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalSelectVehicleByCDEffect._FunctionalSelectVehicleByCDEffect__doTrigger (Runtime class dictionary)
- tutorial.control.functional.FunctionalSelectVehicleByCDEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalSelectVehicleByCDEffect.isInstantaneous (Runtime class dictionary)
- tutorial.control.functional.FunctionalSelectVehicleByCDEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalSelectVehicleByCDEffect.isStillRunning (Runtime class dictionary)
- tutorial.control.functional.FunctionalSelectVehicleByCDEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalSelectVehicleByCDEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalSelectVehicleByCDEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalServiceCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalServiceCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalServiceCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalSetAction — DECLARES_METHOD → tutorial.control.functional.FunctionalSetAction.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetAction — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalSetAllowedToFightEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalSetAllowedToFightEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetAllowedToFightEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalSetGuiItemCriteria — DECLARES_METHOD → tutorial.control.functional.FunctionalSetGuiItemCriteria._playEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetGuiItemCriteria — DECLARES_METHOD → tutorial.control.functional.FunctionalSetGuiItemCriteria.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetGuiItemCriteria — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalSetGuiItemPropertiesEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalSetGuiItemPropertiesEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetGuiItemPropertiesEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalSetGuiItemViewCriteria — DECLARES_METHOD → tutorial.control.functional.FunctionalSetGuiItemViewCriteria._playEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetGuiItemViewCriteria — INHERITS → tutorial.control.functional.FunctionalSetGuiItemCriteria (Runtime class __bases__)
- tutorial.control.functional.FunctionalSetVarAction — DECLARES_METHOD → tutorial.control.functional.FunctionalSetVarAction.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetVarAction — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalShowDialogEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalShowDialogEffect.isInstantaneous (Runtime class dictionary)
- tutorial.control.functional.FunctionalShowDialogEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalShowDialogEffect.isStillRunning (Runtime class dictionary)
- tutorial.control.functional.FunctionalShowDialogEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalShowDialogEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalShowDialogEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalShowWindowEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalShowWindowEffect._setActions (Runtime class dictionary)
- tutorial.control.functional.FunctionalShowWindowEffect — DECLARES_METHOD → tutorial.control.functional.FunctionalShowWindowEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalShowWindowEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalVarCompareCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalVarCompareCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalVarCompareCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalVarDefinedCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalVarDefinedCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalVarDefinedCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalVarSet — DECLARES_METHOD → tutorial.control.functional.FunctionalVarSet.getFirstActual (Runtime class dictionary)
- tutorial.control.functional.FunctionalVarSet — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.FunctionalViewPresentCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalViewPresentCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalViewPresentCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalWindowOnSceneCondition — DECLARES_METHOD → tutorial.control.functional.FunctionalWindowOnSceneCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalWindowOnSceneCondition — INHERITS → tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.GUI_EFFECT_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.GlobalStorage — DECLARES_METHOD → tutorial.control.functional.GlobalStorage.all (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage — DECLARES_METHOD → tutorial.control.functional.GlobalStorage.clearFlags (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage — DECLARES_METHOD → tutorial.control.functional.GlobalStorage.getValue (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage — DECLARES_METHOD → tutorial.control.functional.GlobalStorage.setFlags (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage — DECLARES_METHOD → tutorial.control.functional.GlobalStorage.setValue (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage — DECLARES_METHOD → tutorial.control.functional.GlobalStorage.value (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.GoToSceneEffect — DECLARES_METHOD → tutorial.control.functional.GoToSceneEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.GoToSceneEffect — INHERITS → tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.IItemsCache — DECLARES_METHOD → tutorial.control.functional.IItemsCache.fini (Runtime class dictionary)
- tutorial.control.functional.IItemsCache — DECLARES_METHOD → tutorial.control.functional.IItemsCache.init (Runtime class dictionary)
- tutorial.control.functional.IItemsCache — DECLARES_METHOD → tutorial.control.functional.IItemsCache.onDisconnected (Runtime class dictionary)
- tutorial.control.functional.IItemsCache — DECLARES_METHOD → tutorial.control.functional.IItemsCache.update (Runtime class dictionary)
- tutorial.control.functional.IItemsCache — DECLARES_PROPERTY → tutorial.control.functional.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- tutorial.control.functional.IItemsCache — DECLARES_PROPERTY → tutorial.control.functional.IItemsCache.items (Runtime property descriptor)
- tutorial.control.functional.IItemsCache — DECLARES_PROPERTY → tutorial.control.functional.IItemsCache.waitForSync (Runtime property descriptor)
- tutorial.control.functional.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.applySetting (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.applySettings (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.applyStorages (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.clear (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.clearStorages (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.confirmChanges (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.fini (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.getApplyMethod (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.getSetting (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.init (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.isSettingChanged (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.packSettings (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.previewSetting (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.revertSettings (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_METHOD → tutorial.control.functional.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore — DECLARES_PROPERTY → tutorial.control.functional.ISettingsCore.interfaceScale (Runtime property descriptor)
- tutorial.control.functional.ISettingsCore — DECLARES_PROPERTY → tutorial.control.functional.ISettingsCore.isReady (Runtime property descriptor)
- tutorial.control.functional.ISettingsCore — DECLARES_PROPERTY → tutorial.control.functional.ISettingsCore.options (Runtime property descriptor)
- tutorial.control.functional.ISettingsCore — DECLARES_PROPERTY → tutorial.control.functional.ISettingsCore.serverSettings (Runtime property descriptor)
- tutorial.control.functional.ISettingsCore — DECLARES_PROPERTY → tutorial.control.functional.ISettingsCore.storages (Runtime property descriptor)
- tutorial.control.functional.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.functional.TutorialProxyHolder._bonuses (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.functional.TutorialProxyHolder._cache (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.functional.TutorialProxyHolder._ctrlFactory (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.functional.TutorialProxyHolder._data (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.functional.TutorialProxyHolder._descriptor (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.functional.TutorialProxyHolder._funcChapterCtx (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.functional.TutorialProxyHolder._funcScene (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.functional.TutorialProxyHolder._gui (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.functional.TutorialProxyHolder._sound (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.functional — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- tutorial.control.functional — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- tutorial.control.functional — IMPORTS → Event (Runtime module namespace reference)
- tutorial.control.functional — IMPORTS → helpers.dependency (Runtime module namespace reference)
- tutorial.control.functional — IMPORTS → re (Runtime module namespace reference)
- tutorial.control.functional — IMPORTS → tutorial.control.game_vars (Runtime module namespace reference)
- tutorial.control.functional — IMPORTS → tutorial.data.chapter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:42Z | runtime_introspection | Read-only REPL inventory: 197 symbols and 197 relationships.
