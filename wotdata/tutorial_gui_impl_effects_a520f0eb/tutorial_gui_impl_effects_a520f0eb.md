# tutorial.gui.impl.effects runtime API

- Module: tutorial.gui.impl.effects
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:48Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### tutorial.gui.impl.effects

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EnabledEffectModel", 
    "Factory", 
    "IEffectsFactory", 
    "TUTORIAL_EFFECT_TYPES", 
    "VisibleEffectModel", 
    "_logger", 
    "absolute_import", 
    "getFactory", 
    "logging", 
    "typing"
  ]
}

### tutorial.gui.impl.effects.EnabledEffectModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getEnabled", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.tutorial.effect_model.EffectModel"
  ]
}

### tutorial.gui.impl.effects.EnabledEffectModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.effects.EnabledEffectModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/tutorial/enabled_effect_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.effects.EnabledEffectModel.getEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.effects.EnabledEffectModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/tutorial/enabled_effect_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.effects.EnabledEffectModel.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.effects.EnabledEffectModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/tutorial/enabled_effect_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.effects.Factory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Factory__effectsMap", 
    "_Factory__updateEnabledEffect", 
    "_Factory__updateVisibleEffect", 
    "_Factory__updatersMap", 
    "createEffect", 
    "updateEffect"
  ], 
  "bases": [
    "tutorial.gui.impl.effects.IEffectsFactory"
  ]
}

### tutorial.gui.impl.effects.Factory._Factory__updateEnabledEffect

- Kind: method
- Signature: (effect, effectData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.effects.Factory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "effect", 
      "effectData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/effects.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.effects.Factory._Factory__updateVisibleEffect

- Kind: method
- Signature: (effect, effectData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.effects.Factory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "effect", 
      "effectData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/effects.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.effects.Factory.createEffect

- Kind: method
- Signature: (self, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.effects.Factory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/effects.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.effects.Factory.updateEffect

- Kind: method
- Signature: (self, effect, effectData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.effects.Factory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effect", 
      "effectData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/effects.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.effects.IEffectsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createEffect", 
    "updateEffect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.impl.effects.IEffectsFactory.createEffect

- Kind: method
- Signature: (self, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.effects.IEffectsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/effects.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.effects.IEffectsFactory.updateEffect

- Kind: method
- Signature: (self, effect, effectData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.effects.IEffectsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effect", 
      "effectData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/effects.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.effects.TUTORIAL_EFFECT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "DISPLAY", 
    "ENABLED", 
    "HINT", 
    "OVERLAY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.impl.effects.VisibleEffectModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getVisible", 
    "setVisible"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.tutorial.effect_model.EffectModel"
  ]
}

### tutorial.gui.impl.effects.VisibleEffectModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.effects.VisibleEffectModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/tutorial/visible_effect_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.effects.VisibleEffectModel.getVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.effects.VisibleEffectModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/tutorial/visible_effect_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.effects.VisibleEffectModel.setVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.effects.VisibleEffectModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/tutorial/visible_effect_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.effects._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### tutorial.gui.impl.effects.getFactory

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
    "filename": "scripts/client/tutorial/gui/impl/effects.py", 
    "first_line": 76, 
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

- tutorial.gui.impl.effects.EnabledEffectModel — DECLARES_METHOD → tutorial.gui.impl.effects.EnabledEffectModel._initialize (Runtime class dictionary)
- tutorial.gui.impl.effects.EnabledEffectModel — DECLARES_METHOD → tutorial.gui.impl.effects.EnabledEffectModel.getEnabled (Runtime class dictionary)
- tutorial.gui.impl.effects.EnabledEffectModel — DECLARES_METHOD → tutorial.gui.impl.effects.EnabledEffectModel.setEnabled (Runtime class dictionary)
- tutorial.gui.impl.effects.EnabledEffectModel — INHERITS → gui.impl.gen.view_models.common.tutorial.effect_model.EffectModel (Runtime class __bases__)
- tutorial.gui.impl.effects.Factory — DECLARES_METHOD → tutorial.gui.impl.effects.Factory._Factory__updateEnabledEffect (Runtime class dictionary)
- tutorial.gui.impl.effects.Factory — DECLARES_METHOD → tutorial.gui.impl.effects.Factory._Factory__updateVisibleEffect (Runtime class dictionary)
- tutorial.gui.impl.effects.Factory — DECLARES_METHOD → tutorial.gui.impl.effects.Factory.createEffect (Runtime class dictionary)
- tutorial.gui.impl.effects.Factory — DECLARES_METHOD → tutorial.gui.impl.effects.Factory.updateEffect (Runtime class dictionary)
- tutorial.gui.impl.effects.Factory — INHERITS → tutorial.gui.impl.effects.IEffectsFactory (Runtime class __bases__)
- tutorial.gui.impl.effects.IEffectsFactory — DECLARES_METHOD → tutorial.gui.impl.effects.IEffectsFactory.createEffect (Runtime class dictionary)
- tutorial.gui.impl.effects.IEffectsFactory — DECLARES_METHOD → tutorial.gui.impl.effects.IEffectsFactory.updateEffect (Runtime class dictionary)
- tutorial.gui.impl.effects.IEffectsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.impl.effects.TUTORIAL_EFFECT_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.impl.effects.VisibleEffectModel — DECLARES_METHOD → tutorial.gui.impl.effects.VisibleEffectModel._initialize (Runtime class dictionary)
- tutorial.gui.impl.effects.VisibleEffectModel — DECLARES_METHOD → tutorial.gui.impl.effects.VisibleEffectModel.getVisible (Runtime class dictionary)
- tutorial.gui.impl.effects.VisibleEffectModel — DECLARES_METHOD → tutorial.gui.impl.effects.VisibleEffectModel.setVisible (Runtime class dictionary)
- tutorial.gui.impl.effects.VisibleEffectModel — INHERITS → gui.impl.gen.view_models.common.tutorial.effect_model.EffectModel (Runtime class __bases__)
- tutorial.gui.impl.effects — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.gui.impl.effects — IMPORTS → logging (Runtime module namespace reference)
- tutorial.gui.impl.effects — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:48Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
