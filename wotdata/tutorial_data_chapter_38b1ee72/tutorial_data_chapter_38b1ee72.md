# tutorial.data.chapter runtime API

- Module: tutorial.data.chapter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:44Z
- Symbols: 112
- Resources: 0

## Runtime symbols

### tutorial.data.chapter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "Action", 
    "ActionsHolder", 
    "Bonus", 
    "ChainHint", 
    "Chapter", 
    "Exit", 
    "GameAttribute", 
    "GuiItemCriteria", 
    "GuiItemRef", 
    "GuiItemViewCriteria", 
    "HasID", 
    "HasIDAndTarget", 
    "HasIDConditions", 
    "HasTargetID", 
    "LoadViewData", 
    "Message", 
    "PopUp", 
    "Scene", 
    "SimpleImagePath", 
    "VAR_FINDER_TYPE", 
    "VarSet", 
    "absolute_import", 
    "listvalues", 
    "lmap", 
    "operator"
  ]
}

### tutorial.data.chapter.Action

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addEffect", 
    "clear", 
    "getEffects"
  ], 
  "bases": [
    "tutorial.data.has_id.HasIDAndTarget"
  ]
}

### tutorial.data.chapter.Action.addEffect

- Kind: method
- Signature: (self, effect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Action", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Action.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Action", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Action.getEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Action", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.ActionsHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addAction", 
    "clear", 
    "getAction", 
    "getActionTypes", 
    "getActions", 
    "removeAction", 
    "setActions"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.ActionsHolder.addAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.ActionsHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.ActionsHolder.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.ActionsHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.ActionsHolder.getAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.ActionsHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.ActionsHolder.getActionTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.ActionsHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.ActionsHolder.getActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.ActionsHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.ActionsHolder.removeAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.ActionsHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.ActionsHolder.setActions

- Kind: method
- Signature: (self, actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.ActionsHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Bonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "getAltBonusValuesConditions", 
    "getAltValues", 
    "getMessage", 
    "getValues"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.Bonus.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Bonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Bonus.getAltBonusValuesConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Bonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Bonus.getAltValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Bonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Bonus.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Bonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Bonus.getValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Bonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.ChainHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getArrow", 
    "getHideImmediately", 
    "getPadding", 
    "getText", 
    "hasBox"
  ], 
  "bases": [
    "tutorial.data.chapter.ActionsHolder", 
    "tutorial.data.has_id.HasTargetID"
  ]
}

### tutorial.data.chapter.ChainHint.getArrow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.ChainHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.ChainHint.getHideImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.ChainHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.ChainHint.getPadding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.ChainHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.ChainHint.getText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.ChainHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.ChainHint.hasBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.ChainHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_Chapter__getEffectsList", 
    "addGlobalEffect", 
    "addHasIDEntity", 
    "addScene", 
    "addTrigger", 
    "addVarSet", 
    "clear", 
    "getBonus", 
    "getBonusID", 
    "getBonusMessage", 
    "getFilePath", 
    "getFlags", 
    "getGlobalEffects", 
    "getHasIDEntity", 
    "getInitialScene", 
    "getScene", 
    "getSharedScenePath", 
    "getTrigger", 
    "getVarSets", 
    "hasBonus", 
    "ignoreBonus", 
    "isBonusReceived", 
    "isInScene", 
    "isValid", 
    "setDefaultSceneID", 
    "setFlags", 
    "setInitialSceneID", 
    "setValid"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.Chapter._Chapter__getEffectsList

- Kind: method
- Signature: (self, isPostScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPostScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.addGlobalEffect

- Kind: method
- Signature: (self, effect, isPostScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effect", 
      "isPostScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.addHasIDEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.addScene

- Kind: method
- Signature: (self, scene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.addTrigger

- Kind: method
- Signature: (self, trigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "trigger"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.addVarSet

- Kind: method
- Signature: (self, varSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "varSet"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.getBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.getBonusID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.getBonusMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.getFilePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.getGlobalEffects

- Kind: method
- Signature: (self, isPostScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPostScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.getHasIDEntity

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.getInitialScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.getScene

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.getSharedScenePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.getTrigger

- Kind: method
- Signature: (self, triggerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.getVarSets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.hasBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.ignoreBonus

- Kind: method
- Signature: (self, bonusCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.isBonusReceived

- Kind: method
- Signature: (self, bonusCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.isInScene

- Kind: method
- Signature: (self, scene, nextSceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scene", 
      "nextSceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.setDefaultSceneID

- Kind: method
- Signature: (self, defaultSceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultSceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.setFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.setInitialSceneID

- Kind: method
- Signature: (self, initialSceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialSceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Chapter.setValid

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Exit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getFinishDelay", 
    "getNextChapter", 
    "getNextDelay", 
    "isSpeakOver"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.Exit.getFinishDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Exit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Exit.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Exit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Exit.getNextDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Exit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Exit.isSpeakOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Exit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.GameAttribute

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getArgs", 
    "getName"
  ], 
  "bases": [
    "tutorial.data.has_id.HasIDAndTarget"
  ]
}

### tutorial.data.chapter.GameAttribute.getArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.GameAttribute", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.GameAttribute.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.GameAttribute", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.GuiItemCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "tutorial.data.has_id.HasIDAndTarget"
  ]
}

### tutorial.data.chapter.GuiItemCriteria.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.GuiItemCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.GuiItemRef

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addNotOnSceneEffect", 
    "addOnSceneEffect", 
    "clear", 
    "getConditions", 
    "getNotOnSceneEffects", 
    "getOnSceneEffects"
  ], 
  "bases": [
    "tutorial.data.has_id.HasTargetID"
  ]
}

### tutorial.data.chapter.GuiItemRef.addNotOnSceneEffect

- Kind: method
- Signature: (self, effect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.GuiItemRef", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.GuiItemRef.addOnSceneEffect

- Kind: method
- Signature: (self, effect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.GuiItemRef", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.GuiItemRef.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.GuiItemRef", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.GuiItemRef.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.GuiItemRef", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.GuiItemRef.getNotOnSceneEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.GuiItemRef", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.GuiItemRef.getOnSceneEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.GuiItemRef", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.GuiItemViewCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getComponentIDs", 
    "getValue"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.GuiItemViewCriteria.getComponentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.GuiItemViewCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.GuiItemViewCriteria.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.GuiItemViewCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.HasID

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

### tutorial.data.chapter.HasID.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.HasID", 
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

### tutorial.data.chapter.HasID.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.HasID", 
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

### tutorial.data.chapter.HasID.setID

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.HasID", 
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

### tutorial.data.chapter.HasIDAndTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.has_id.HasID", 
    "tutorial.data.has_id.HasTargetID"
  ]
}

### tutorial.data.chapter.HasIDConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "appendEitherBlock", 
    "clear", 
    "eitherBlocks"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.HasIDConditions.appendEitherBlock

- Kind: method
- Signature: (self, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.HasIDConditions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.HasIDConditions.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.HasIDConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.HasIDConditions.eitherBlocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.HasIDConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.HasTargetID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTargetID", 
    "setTargetID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasTargetID"
  ]
}

### tutorial.data.chapter.HasTargetID.getTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.HasTargetID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.HasTargetID.setTargetID

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.HasTargetID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.LoadViewData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getAlias", 
    "getCtx", 
    "getScope"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.LoadViewData.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.LoadViewData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.LoadViewData.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.LoadViewData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.LoadViewData.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.LoadViewData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Message

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getGuiType", 
    "getText"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.Message.getGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Message", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Message.getText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Message", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.PopUp

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getContent", 
    "getVarRef", 
    "isContentFull"
  ], 
  "bases": [
    "tutorial.data.chapter.ActionsHolder"
  ]
}

### tutorial.data.chapter.PopUp.getContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.PopUp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.PopUp.getVarRef

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.PopUp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.PopUp.isContentFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.PopUp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Scene

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addEffect", 
    "addGuiItem", 
    "addPostEffect", 
    "clear", 
    "getEffects", 
    "getGuiItem", 
    "getGuiItems", 
    "getPostEffects"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.Scene.addEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Scene", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effect", 
      "front"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Scene.addGuiItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Scene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Scene.addPostEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Scene", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "postEffect", 
      "front"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Scene.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Scene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Scene.getEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Scene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Scene.getGuiItem

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Scene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Scene.getGuiItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Scene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.Scene.getPostEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.Scene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.SimpleImagePath

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getImagePaths"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.SimpleImagePath.getImagePaths

- Kind: method
- Signature: (self, varSummary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.chapter.SimpleImagePath", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "varSummary"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.VAR_FINDER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "GAME_ATTRIBUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.chapter.VarSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.chapter.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.data.chapter.ActionsHolder — DECLARES_METHOD → tutorial.data.chapter.ActionsHolder.addAction (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder — DECLARES_METHOD → tutorial.data.chapter.ActionsHolder.clear (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder — DECLARES_METHOD → tutorial.data.chapter.ActionsHolder.getAction (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder — DECLARES_METHOD → tutorial.data.chapter.ActionsHolder.getActionTypes (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder — DECLARES_METHOD → tutorial.data.chapter.ActionsHolder.getActions (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder — DECLARES_METHOD → tutorial.data.chapter.ActionsHolder.removeAction (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder — DECLARES_METHOD → tutorial.data.chapter.ActionsHolder.setActions (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.Action — DECLARES_METHOD → tutorial.data.chapter.Action.addEffect (Runtime class dictionary)
- tutorial.data.chapter.Action — DECLARES_METHOD → tutorial.data.chapter.Action.clear (Runtime class dictionary)
- tutorial.data.chapter.Action — DECLARES_METHOD → tutorial.data.chapter.Action.getEffects (Runtime class dictionary)
- tutorial.data.chapter.Action — INHERITS → tutorial.data.has_id.HasIDAndTarget (Runtime class __bases__)
- tutorial.data.chapter.Bonus — DECLARES_METHOD → tutorial.data.chapter.Bonus.clear (Runtime class dictionary)
- tutorial.data.chapter.Bonus — DECLARES_METHOD → tutorial.data.chapter.Bonus.getAltBonusValuesConditions (Runtime class dictionary)
- tutorial.data.chapter.Bonus — DECLARES_METHOD → tutorial.data.chapter.Bonus.getAltValues (Runtime class dictionary)
- tutorial.data.chapter.Bonus — DECLARES_METHOD → tutorial.data.chapter.Bonus.getMessage (Runtime class dictionary)
- tutorial.data.chapter.Bonus — DECLARES_METHOD → tutorial.data.chapter.Bonus.getValues (Runtime class dictionary)
- tutorial.data.chapter.Bonus — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.ChainHint — DECLARES_METHOD → tutorial.data.chapter.ChainHint.getArrow (Runtime class dictionary)
- tutorial.data.chapter.ChainHint — DECLARES_METHOD → tutorial.data.chapter.ChainHint.getHideImmediately (Runtime class dictionary)
- tutorial.data.chapter.ChainHint — DECLARES_METHOD → tutorial.data.chapter.ChainHint.getPadding (Runtime class dictionary)
- tutorial.data.chapter.ChainHint — DECLARES_METHOD → tutorial.data.chapter.ChainHint.getText (Runtime class dictionary)
- tutorial.data.chapter.ChainHint — DECLARES_METHOD → tutorial.data.chapter.ChainHint.hasBox (Runtime class dictionary)
- tutorial.data.chapter.ChainHint — INHERITS → tutorial.data.chapter.ActionsHolder (Runtime class __bases__)
- tutorial.data.chapter.ChainHint — INHERITS → tutorial.data.has_id.HasTargetID (Runtime class __bases__)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter._Chapter__getEffectsList (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.addGlobalEffect (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.addHasIDEntity (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.addScene (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.addTrigger (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.addVarSet (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.clear (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.getBonus (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.getBonusID (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.getBonusMessage (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.getFilePath (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.getFlags (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.getGlobalEffects (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.getHasIDEntity (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.getInitialScene (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.getScene (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.getSharedScenePath (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.getTrigger (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.getVarSets (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.hasBonus (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.ignoreBonus (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.isBonusReceived (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.isInScene (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.isValid (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.setDefaultSceneID (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.setFlags (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.setInitialSceneID (Runtime class dictionary)
- tutorial.data.chapter.Chapter — DECLARES_METHOD → tutorial.data.chapter.Chapter.setValid (Runtime class dictionary)
- tutorial.data.chapter.Chapter — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.Exit — DECLARES_METHOD → tutorial.data.chapter.Exit.getFinishDelay (Runtime class dictionary)
- tutorial.data.chapter.Exit — DECLARES_METHOD → tutorial.data.chapter.Exit.getNextChapter (Runtime class dictionary)
- tutorial.data.chapter.Exit — DECLARES_METHOD → tutorial.data.chapter.Exit.getNextDelay (Runtime class dictionary)
- tutorial.data.chapter.Exit — DECLARES_METHOD → tutorial.data.chapter.Exit.isSpeakOver (Runtime class dictionary)
- tutorial.data.chapter.Exit — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.GameAttribute — DECLARES_METHOD → tutorial.data.chapter.GameAttribute.getArgs (Runtime class dictionary)
- tutorial.data.chapter.GameAttribute — DECLARES_METHOD → tutorial.data.chapter.GameAttribute.getName (Runtime class dictionary)
- tutorial.data.chapter.GameAttribute — INHERITS → tutorial.data.has_id.HasIDAndTarget (Runtime class __bases__)
- tutorial.data.chapter.GuiItemCriteria — DECLARES_METHOD → tutorial.data.chapter.GuiItemCriteria.getValue (Runtime class dictionary)
- tutorial.data.chapter.GuiItemCriteria — INHERITS → tutorial.data.has_id.HasIDAndTarget (Runtime class __bases__)
- tutorial.data.chapter.GuiItemRef — DECLARES_METHOD → tutorial.data.chapter.GuiItemRef.addNotOnSceneEffect (Runtime class dictionary)
- tutorial.data.chapter.GuiItemRef — DECLARES_METHOD → tutorial.data.chapter.GuiItemRef.addOnSceneEffect (Runtime class dictionary)
- tutorial.data.chapter.GuiItemRef — DECLARES_METHOD → tutorial.data.chapter.GuiItemRef.clear (Runtime class dictionary)
- tutorial.data.chapter.GuiItemRef — DECLARES_METHOD → tutorial.data.chapter.GuiItemRef.getConditions (Runtime class dictionary)
- tutorial.data.chapter.GuiItemRef — DECLARES_METHOD → tutorial.data.chapter.GuiItemRef.getNotOnSceneEffects (Runtime class dictionary)
- tutorial.data.chapter.GuiItemRef — DECLARES_METHOD → tutorial.data.chapter.GuiItemRef.getOnSceneEffects (Runtime class dictionary)
- tutorial.data.chapter.GuiItemRef — INHERITS → tutorial.data.has_id.HasTargetID (Runtime class __bases__)
- tutorial.data.chapter.GuiItemViewCriteria — DECLARES_METHOD → tutorial.data.chapter.GuiItemViewCriteria.getComponentIDs (Runtime class dictionary)
- tutorial.data.chapter.GuiItemViewCriteria — DECLARES_METHOD → tutorial.data.chapter.GuiItemViewCriteria.getValue (Runtime class dictionary)
- tutorial.data.chapter.GuiItemViewCriteria — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.HasIDAndTarget — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.HasIDAndTarget — INHERITS → tutorial.data.has_id.HasTargetID (Runtime class __bases__)
- tutorial.data.chapter.HasIDConditions — DECLARES_METHOD → tutorial.data.chapter.HasIDConditions.appendEitherBlock (Runtime class dictionary)
- tutorial.data.chapter.HasIDConditions — DECLARES_METHOD → tutorial.data.chapter.HasIDConditions.clear (Runtime class dictionary)
- tutorial.data.chapter.HasIDConditions — DECLARES_METHOD → tutorial.data.chapter.HasIDConditions.eitherBlocks (Runtime class dictionary)
- tutorial.data.chapter.HasIDConditions — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.HasID — DECLARES_METHOD → tutorial.data.chapter.HasID.getID (Runtime class dictionary)
- tutorial.data.chapter.HasID — DECLARES_METHOD → tutorial.data.chapter.HasID.getType (Runtime class dictionary)
- tutorial.data.chapter.HasID — DECLARES_METHOD → tutorial.data.chapter.HasID.setID (Runtime class dictionary)
- tutorial.data.chapter.HasID — INHERITS → tutorial.data.has_id.IHasID (Runtime class __bases__)
- tutorial.data.chapter.HasTargetID — DECLARES_METHOD → tutorial.data.chapter.HasTargetID.getTargetID (Runtime class dictionary)
- tutorial.data.chapter.HasTargetID — DECLARES_METHOD → tutorial.data.chapter.HasTargetID.setTargetID (Runtime class dictionary)
- tutorial.data.chapter.HasTargetID — INHERITS → tutorial.data.has_id.IHasTargetID (Runtime class __bases__)
- tutorial.data.chapter.LoadViewData — DECLARES_METHOD → tutorial.data.chapter.LoadViewData.getAlias (Runtime class dictionary)
- tutorial.data.chapter.LoadViewData — DECLARES_METHOD → tutorial.data.chapter.LoadViewData.getCtx (Runtime class dictionary)
- tutorial.data.chapter.LoadViewData — DECLARES_METHOD → tutorial.data.chapter.LoadViewData.getScope (Runtime class dictionary)
- tutorial.data.chapter.LoadViewData — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.Message — DECLARES_METHOD → tutorial.data.chapter.Message.getGuiType (Runtime class dictionary)
- tutorial.data.chapter.Message — DECLARES_METHOD → tutorial.data.chapter.Message.getText (Runtime class dictionary)
- tutorial.data.chapter.Message — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.PopUp — DECLARES_METHOD → tutorial.data.chapter.PopUp.getContent (Runtime class dictionary)
- tutorial.data.chapter.PopUp — DECLARES_METHOD → tutorial.data.chapter.PopUp.getVarRef (Runtime class dictionary)
- tutorial.data.chapter.PopUp — DECLARES_METHOD → tutorial.data.chapter.PopUp.isContentFull (Runtime class dictionary)
- tutorial.data.chapter.PopUp — INHERITS → tutorial.data.chapter.ActionsHolder (Runtime class __bases__)
- tutorial.data.chapter.Scene — DECLARES_METHOD → tutorial.data.chapter.Scene.addEffect (Runtime class dictionary)
- tutorial.data.chapter.Scene — DECLARES_METHOD → tutorial.data.chapter.Scene.addGuiItem (Runtime class dictionary)
- tutorial.data.chapter.Scene — DECLARES_METHOD → tutorial.data.chapter.Scene.addPostEffect (Runtime class dictionary)
- tutorial.data.chapter.Scene — DECLARES_METHOD → tutorial.data.chapter.Scene.clear (Runtime class dictionary)
- tutorial.data.chapter.Scene — DECLARES_METHOD → tutorial.data.chapter.Scene.getEffects (Runtime class dictionary)
- tutorial.data.chapter.Scene — DECLARES_METHOD → tutorial.data.chapter.Scene.getGuiItem (Runtime class dictionary)
- tutorial.data.chapter.Scene — DECLARES_METHOD → tutorial.data.chapter.Scene.getGuiItems (Runtime class dictionary)
- tutorial.data.chapter.Scene — DECLARES_METHOD → tutorial.data.chapter.Scene.getPostEffects (Runtime class dictionary)
- tutorial.data.chapter.Scene — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.SimpleImagePath — DECLARES_METHOD → tutorial.data.chapter.SimpleImagePath.getImagePaths (Runtime class dictionary)
- tutorial.data.chapter.SimpleImagePath — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.VAR_FINDER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.data.chapter.VarSet — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:44Z | runtime_introspection | Read-only REPL inventory: 112 symbols and 112 relationships.
