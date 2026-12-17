# tutorial.control runtime API

- Module: tutorial.control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:42Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### tutorial.control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "CONDITION_TYPE", 
    "ContentQuery", 
    "ControlsFactory", 
    "EFFECT_TYPE_NAMES", 
    "LOG_ERROR", 
    "TutorialProxyHolder", 
    "Weaver", 
    "absolute_import", 
    "clearTutorialProxy", 
    "context", 
    "functional", 
    "g_tutorialWeaver", 
    "game_vars", 
    "getServerSettings", 
    "listener", 
    "setTutorialProxy", 
    "states", 
    "summary"
  ]
}

### tutorial.control.CONDITION_TYPE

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

### tutorial.control.ContentQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getVar", 
    "invoke"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.ContentQuery.getVar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.ContentQuery", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "varID", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.ContentQuery.invoke

- Kind: method
- Signature: (self, content, varID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.ContentQuery", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "content", 
      "varID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.ControlsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "createBonuses", 
    "createContentQuery", 
    "createCustomFuncCondition", 
    "createFuncChapterCtx", 
    "createFuncEffect", 
    "createFuncEffects", 
    "createFuncScene", 
    "createSoundPlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.ControlsFactory.createBonuses

- Kind: method
- Signature: (self, completed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.ControlsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.ControlsFactory.createContentQuery

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.ControlsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.ControlsFactory.createCustomFuncCondition

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.ControlsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.ControlsFactory.createFuncChapterCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.ControlsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.ControlsFactory.createFuncEffect

- Kind: method
- Signature: (self, effect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.ControlsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.ControlsFactory.createFuncEffects

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.ControlsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.ControlsFactory.createFuncScene

- Kind: method
- Signature: (self, sceneModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.ControlsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.ControlsFactory.createSoundPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.ControlsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.LOG_ERROR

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

### tutorial.control.TutorialProxyHolder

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

### tutorial.control.TutorialProxyHolder._bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._ctrlFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._funcChapterCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._funcScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.TutorialProxyHolder._sound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.TutorialProxyHolder"
}

### tutorial.control.Weaver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Weaver__pointcuts", 
    "addAspect", 
    "avoid", 
    "clear", 
    "findPointcut", 
    "weave"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.Weaver.addAspect

- Kind: method
- Signature: (self, idx, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.Weaver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "aspect"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### tutorial.control.Weaver.avoid

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.Weaver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.Weaver.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.Weaver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.Weaver.findPointcut

- Kind: method
- Signature: (self, pointcut)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.Weaver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointcut"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.Weaver.weave

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.Weaver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### tutorial.control.clearTutorialProxy

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.getServerSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.control.setTutorialProxy

- Kind: function
- Signature: (tutorial)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tutorial"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/__init__.py", 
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

- tutorial.control.CONDITION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.ContentQuery — DECLARES_METHOD → tutorial.control.ContentQuery.getVar (Runtime class dictionary)
- tutorial.control.ContentQuery — DECLARES_METHOD → tutorial.control.ContentQuery.invoke (Runtime class dictionary)
- tutorial.control.ContentQuery — INHERITS → tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.ControlsFactory — DECLARES_METHOD → tutorial.control.ControlsFactory.createBonuses (Runtime class dictionary)
- tutorial.control.ControlsFactory — DECLARES_METHOD → tutorial.control.ControlsFactory.createContentQuery (Runtime class dictionary)
- tutorial.control.ControlsFactory — DECLARES_METHOD → tutorial.control.ControlsFactory.createCustomFuncCondition (Runtime class dictionary)
- tutorial.control.ControlsFactory — DECLARES_METHOD → tutorial.control.ControlsFactory.createFuncChapterCtx (Runtime class dictionary)
- tutorial.control.ControlsFactory — DECLARES_METHOD → tutorial.control.ControlsFactory.createFuncEffect (Runtime class dictionary)
- tutorial.control.ControlsFactory — DECLARES_METHOD → tutorial.control.ControlsFactory.createFuncEffects (Runtime class dictionary)
- tutorial.control.ControlsFactory — DECLARES_METHOD → tutorial.control.ControlsFactory.createFuncScene (Runtime class dictionary)
- tutorial.control.ControlsFactory — DECLARES_METHOD → tutorial.control.ControlsFactory.createSoundPlayer (Runtime class dictionary)
- tutorial.control.ControlsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.TutorialProxyHolder._bonuses (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.TutorialProxyHolder._cache (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.TutorialProxyHolder._ctrlFactory (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.TutorialProxyHolder._data (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.TutorialProxyHolder._descriptor (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.TutorialProxyHolder._funcChapterCtx (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.TutorialProxyHolder._funcScene (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.TutorialProxyHolder._gui (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.TutorialProxyHolder._sound (Runtime property descriptor)
- tutorial.control.TutorialProxyHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.Weaver — DECLARES_METHOD → tutorial.control.Weaver.addAspect (Runtime class dictionary)
- tutorial.control.Weaver — DECLARES_METHOD → tutorial.control.Weaver.avoid (Runtime class dictionary)
- tutorial.control.Weaver — DECLARES_METHOD → tutorial.control.Weaver.clear (Runtime class dictionary)
- tutorial.control.Weaver — DECLARES_METHOD → tutorial.control.Weaver.findPointcut (Runtime class dictionary)
- tutorial.control.Weaver — DECLARES_METHOD → tutorial.control.Weaver.weave (Runtime class dictionary)
- tutorial.control.Weaver — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control — IMPORTS → BigWorld (Runtime module namespace reference)
- tutorial.control — IMPORTS → tutorial.control.context (Runtime module namespace reference)
- tutorial.control — IMPORTS → tutorial.control.functional (Runtime module namespace reference)
- tutorial.control — IMPORTS → tutorial.control.game_vars (Runtime module namespace reference)
- tutorial.control — IMPORTS → tutorial.control.listener (Runtime module namespace reference)
- tutorial.control — IMPORTS → tutorial.control.states (Runtime module namespace reference)
- tutorial.control — IMPORTS → tutorial.control.summary (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:42Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 36 relationships.
