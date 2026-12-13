# tutorial.control.states runtime API

- Module: tutorial.control.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:59Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### tutorial.control.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "LOG_DEBUG", 
    "STATE_LEARNING", 
    "STATE_LOADING", 
    "STATE_NEXT_SCENE", 
    "STATE_RUN_EFFECTS", 
    "STATE_WAIT_SCENE", 
    "TutorialProxyHolder", 
    "TutorialStateLearning", 
    "TutorialStateLoading", 
    "TutorialStateNextScene", 
    "TutorialStateRunEffects", 
    "TutorialStateWaitScene", 
    "_TutorialState", 
    "_statesFactory", 
    "absolute_import", 
    "factory"
  ]
}

### tutorial.control.states.LOG_DEBUG

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.states.STATE_LEARNING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### tutorial.control.states.STATE_LOADING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### tutorial.control.states.STATE_NEXT_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### tutorial.control.states.STATE_RUN_EFFECTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### tutorial.control.states.STATE_WAIT_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### tutorial.control.states.TutorialProxyHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### tutorial.control.states.TutorialProxyHolder._bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._ctrlFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._funcChapterCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._funcScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialProxyHolder._sound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.states.TutorialProxyHolder"
}

### tutorial.control.states.TutorialStateLearning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "allowedToSwitch", 
    "tick"
  ], 
  "bases": [
    "tutorial.control.states._TutorialState"
  ]
}

### tutorial.control.states.TutorialStateLearning.allowedToSwitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateLearning"
}

### tutorial.control.states.TutorialStateLearning.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateLearning"
}

### tutorial.control.states.TutorialStateLoading

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "tick"
  ], 
  "bases": [
    "tutorial.control.states._TutorialState"
  ]
}

### tutorial.control.states.TutorialStateLoading.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateLoading"
}

### tutorial.control.states.TutorialStateNextScene

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TutorialStateNextScene__checkScene", 
    "destroy", 
    "tick"
  ], 
  "bases": [
    "tutorial.control.states._TutorialState"
  ]
}

### tutorial.control.states.TutorialStateNextScene._TutorialStateNextScene__checkScene

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateNextScene"
}

### tutorial.control.states.TutorialStateNextScene.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateNextScene"
}

### tutorial.control.states.TutorialStateNextScene.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateNextScene"
}

### tutorial.control.states.TutorialStateRunEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TutorialStateRunEffects__clearCurrent", 
    "allowedToSwitch", 
    "destroy", 
    "setInput", 
    "tick", 
    "unlock"
  ], 
  "bases": [
    "tutorial.control.states._TutorialState"
  ]
}

### tutorial.control.states.TutorialStateRunEffects._TutorialStateRunEffects__clearCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateRunEffects"
}

### tutorial.control.states.TutorialStateRunEffects.allowedToSwitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateRunEffects"
}

### tutorial.control.states.TutorialStateRunEffects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateRunEffects"
}

### tutorial.control.states.TutorialStateRunEffects.setInput

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateRunEffects"
}

### tutorial.control.states.TutorialStateRunEffects.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateRunEffects"
}

### tutorial.control.states.TutorialStateRunEffects.unlock

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateRunEffects"
}

### tutorial.control.states.TutorialStateWaitScene

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_TutorialStateWaitScene__checkScene", 
    "allowedToSwitch", 
    "destroy", 
    "setInput", 
    "tick"
  ], 
  "bases": [
    "tutorial.control.states._TutorialState"
  ]
}

### tutorial.control.states.TutorialStateWaitScene._TutorialStateWaitScene__checkScene

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateWaitScene"
}

### tutorial.control.states.TutorialStateWaitScene.allowedToSwitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateWaitScene"
}

### tutorial.control.states.TutorialStateWaitScene.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateWaitScene"
}

### tutorial.control.states.TutorialStateWaitScene.setInput

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateWaitScene"
}

### tutorial.control.states.TutorialStateWaitScene.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states.TutorialStateWaitScene"
}

### tutorial.control.states._TutorialState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_processEvent", 
    "allowedToSwitch", 
    "destroy", 
    "setInput", 
    "tick", 
    "unlock"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.states._TutorialState._processEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states._TutorialState"
}

### tutorial.control.states._TutorialState.allowedToSwitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states._TutorialState"
}

### tutorial.control.states._TutorialState.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states._TutorialState"
}

### tutorial.control.states._TutorialState.setInput

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states._TutorialState"
}

### tutorial.control.states._TutorialState.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states._TutorialState"
}

### tutorial.control.states._TutorialState.unlock

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.states._TutorialState"
}

### tutorial.control.states.factory

- Kind: function
- Signature: (stateIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.control.states.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.states.TutorialProxyHolder._bonuses (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.states.TutorialProxyHolder._cache (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.states.TutorialProxyHolder._ctrlFactory (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.states.TutorialProxyHolder._data (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.states.TutorialProxyHolder._descriptor (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.states.TutorialProxyHolder._funcChapterCtx (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.states.TutorialProxyHolder._funcScene (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.states.TutorialProxyHolder._gui (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.states.TutorialProxyHolder._sound (Runtime property descriptor)
- tutorial.control.states.TutorialProxyHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.states.TutorialStateLearning — DECLARES_METHOD → tutorial.control.states.TutorialStateLearning.allowedToSwitch (Runtime class dictionary)
- tutorial.control.states.TutorialStateLearning — DECLARES_METHOD → tutorial.control.states.TutorialStateLearning.tick (Runtime class dictionary)
- tutorial.control.states.TutorialStateLearning — INHERITS → tutorial.control.states._TutorialState (Runtime class __bases__)
- tutorial.control.states.TutorialStateLoading — DECLARES_METHOD → tutorial.control.states.TutorialStateLoading.tick (Runtime class dictionary)
- tutorial.control.states.TutorialStateLoading — INHERITS → tutorial.control.states._TutorialState (Runtime class __bases__)
- tutorial.control.states.TutorialStateNextScene — DECLARES_METHOD → tutorial.control.states.TutorialStateNextScene._TutorialStateNextScene__checkScene (Runtime class dictionary)
- tutorial.control.states.TutorialStateNextScene — DECLARES_METHOD → tutorial.control.states.TutorialStateNextScene.destroy (Runtime class dictionary)
- tutorial.control.states.TutorialStateNextScene — DECLARES_METHOD → tutorial.control.states.TutorialStateNextScene.tick (Runtime class dictionary)
- tutorial.control.states.TutorialStateNextScene — INHERITS → tutorial.control.states._TutorialState (Runtime class __bases__)
- tutorial.control.states.TutorialStateRunEffects — DECLARES_METHOD → tutorial.control.states.TutorialStateRunEffects._TutorialStateRunEffects__clearCurrent (Runtime class dictionary)
- tutorial.control.states.TutorialStateRunEffects — DECLARES_METHOD → tutorial.control.states.TutorialStateRunEffects.allowedToSwitch (Runtime class dictionary)
- tutorial.control.states.TutorialStateRunEffects — DECLARES_METHOD → tutorial.control.states.TutorialStateRunEffects.destroy (Runtime class dictionary)
- tutorial.control.states.TutorialStateRunEffects — DECLARES_METHOD → tutorial.control.states.TutorialStateRunEffects.setInput (Runtime class dictionary)
- tutorial.control.states.TutorialStateRunEffects — DECLARES_METHOD → tutorial.control.states.TutorialStateRunEffects.tick (Runtime class dictionary)
- tutorial.control.states.TutorialStateRunEffects — DECLARES_METHOD → tutorial.control.states.TutorialStateRunEffects.unlock (Runtime class dictionary)
- tutorial.control.states.TutorialStateRunEffects — INHERITS → tutorial.control.states._TutorialState (Runtime class __bases__)
- tutorial.control.states.TutorialStateWaitScene — DECLARES_METHOD → tutorial.control.states.TutorialStateWaitScene._TutorialStateWaitScene__checkScene (Runtime class dictionary)
- tutorial.control.states.TutorialStateWaitScene — DECLARES_METHOD → tutorial.control.states.TutorialStateWaitScene.allowedToSwitch (Runtime class dictionary)
- tutorial.control.states.TutorialStateWaitScene — DECLARES_METHOD → tutorial.control.states.TutorialStateWaitScene.destroy (Runtime class dictionary)
- tutorial.control.states.TutorialStateWaitScene — DECLARES_METHOD → tutorial.control.states.TutorialStateWaitScene.setInput (Runtime class dictionary)
- tutorial.control.states.TutorialStateWaitScene — DECLARES_METHOD → tutorial.control.states.TutorialStateWaitScene.tick (Runtime class dictionary)
- tutorial.control.states.TutorialStateWaitScene — INHERITS → tutorial.control.states._TutorialState (Runtime class __bases__)
- tutorial.control.states._TutorialState — DECLARES_METHOD → tutorial.control.states._TutorialState._processEvent (Runtime class dictionary)
- tutorial.control.states._TutorialState — DECLARES_METHOD → tutorial.control.states._TutorialState.allowedToSwitch (Runtime class dictionary)
- tutorial.control.states._TutorialState — DECLARES_METHOD → tutorial.control.states._TutorialState.destroy (Runtime class dictionary)
- tutorial.control.states._TutorialState — DECLARES_METHOD → tutorial.control.states._TutorialState.setInput (Runtime class dictionary)
- tutorial.control.states._TutorialState — DECLARES_METHOD → tutorial.control.states._TutorialState.tick (Runtime class dictionary)
- tutorial.control.states._TutorialState — DECLARES_METHOD → tutorial.control.states._TutorialState.unlock (Runtime class dictionary)
- tutorial.control.states._TutorialState — INHERITS → tutorial.control.TutorialProxyHolder (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:59Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 39 relationships.
