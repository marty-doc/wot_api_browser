# gui.Scaleform.framework.managers.TutorialManager runtime API

- Module: gui.Scaleform.framework.managers.TutorialManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:33Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.managers.TutorialManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Event", 
    "EventManager", 
    "ScaleformTutorialManager", 
    "TutorialManagerMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.framework.managers.TutorialManager.Event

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

### gui.Scaleform.framework.managers.TutorialManager.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.Event", 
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

### gui.Scaleform.framework.managers.TutorialManager.EventManager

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

### gui.Scaleform.framework.managers.TutorialManager.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.EventManager", 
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

### gui.Scaleform.framework.managers.TutorialManager.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.EventManager"
}

### gui.Scaleform.framework.managers.TutorialManager.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.EventManager", 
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

### gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "onComponentDisposed", 
    "onComponentFound", 
    "onEffectCompleted", 
    "onTriggerActivated"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.TutorialManagerMeta.TutorialManagerMeta"
  ]
}

### gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/TutorialManager.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onComponentDisposed

- Kind: method
- Signature: (self, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/TutorialManager.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onComponentFound

- Kind: method
- Signature: (self, componentId, viewTutorialId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentId", 
      "viewTutorialId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/TutorialManager.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onEffectCompleted

- Kind: method
- Signature: (self, componentId, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentId", 
      "effectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/TutorialManager.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onTriggerActivated

- Kind: method
- Signature: (self, componentId, triggerId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentId", 
      "triggerId", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/TutorialManager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "as_disposeExternalComponentS", 
    "as_externalComponentFoundS", 
    "as_getComponentGlobalBoundsS", 
    "as_getComponentPathS", 
    "as_hideEffectS", 
    "as_setComponentViewCriteriaS", 
    "as_setConditionsS", 
    "as_setCriteriaS", 
    "as_setDescriptionsS", 
    "as_setSystemEnabledS", 
    "as_setTriggersS", 
    "as_showEffectS", 
    "as_updateExternalComponentS", 
    "onComponentDisposed", 
    "onComponentFound", 
    "onEffectCompleted", 
    "onTriggerActivated", 
    "onUbTrackedVarChanged"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_disposeExternalComponentS

- Kind: method
- Signature: (self, componentID, viewTutorialId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewTutorialId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_externalComponentFoundS

- Kind: method
- Signature: (self, componentID, viewTutorialId, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewTutorialId", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_getComponentGlobalBoundsS

- Kind: method
- Signature: (self, viewTutorialId, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewTutorialId", 
      "componentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_getComponentPathS

- Kind: method
- Signature: (self, viewTutorialId, botNetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewTutorialId", 
      "botNetID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_hideEffectS

- Kind: method
- Signature: (self, viewTutorialId, componentId, effType, builder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "viewTutorialId", 
      "componentId", 
      "effType", 
      "builder"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setComponentViewCriteriaS

- Kind: method
- Signature: (self, componentId, viewTutorialId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentId", 
      "viewTutorialId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setConditionsS

- Kind: method
- Signature: (self, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "conditions"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setCriteriaS

- Kind: method
- Signature: (self, criteriaName, criteriaValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteriaName", 
      "criteriaValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setDescriptionsS

- Kind: method
- Signature: (self, descriptions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptions"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setSystemEnabledS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setTriggersS

- Kind: method
- Signature: (self, componentId, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentId", 
      "triggers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_showEffectS

- Kind: method
- Signature: (self, viewTutorialId, componentId, effType, builderData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "viewTutorialId", 
      "componentId", 
      "effType", 
      "builderData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_updateExternalComponentS

- Kind: method
- Signature: (self, componentID, viewTutorialId, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewTutorialId", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onComponentDisposed

- Kind: method
- Signature: (self, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onComponentFound

- Kind: method
- Signature: (self, componentId, viewTutorialId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentId", 
      "viewTutorialId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onEffectCompleted

- Kind: method
- Signature: (self, componentId, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentId", 
      "effectType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onTriggerActivated

- Kind: method
- Signature: (self, componentId, triggerId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentId", 
      "triggerId", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onUbTrackedVarChanged

- Kind: method
- Signature: (self, viewTutorialId, botNetID, varName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "viewTutorialId", 
      "botNetID", 
      "varName", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py", 
    "first_line": 27, 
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

- gui.Scaleform.framework.managers.TutorialManager.EventManager — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.EventManager.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.EventManager — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.EventManager.register (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.EventManager — DECLARES_PROPERTY → gui.Scaleform.framework.managers.TutorialManager.EventManager.hasAnyListener (Runtime property descriptor)
- gui.Scaleform.framework.managers.TutorialManager.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.TutorialManager.Event — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.Event.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onComponentDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onComponentFound (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onEffectCompleted (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onTriggerActivated (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager — INHERITS → gui.Scaleform.framework.entities.abstract.TutorialManagerMeta.TutorialManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_disposeExternalComponentS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_externalComponentFoundS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_getComponentGlobalBoundsS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_getComponentPathS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_hideEffectS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setComponentViewCriteriaS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setConditionsS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setCriteriaS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setDescriptionsS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setSystemEnabledS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setTriggersS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_showEffectS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_updateExternalComponentS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onComponentDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onComponentFound (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onEffectCompleted (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onTriggerActivated (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onUbTrackedVarChanged (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:33Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 31 relationships.
