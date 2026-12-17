# DeathComponent runtime API

- Module: DeathComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:58Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### DeathComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ChangeModelOnDeathComponent", 
    "DeathComponent", 
    "DeathComponentDescriptor", 
    "DeathComponentSystem", 
    "EffectOnDeathComponent", 
    "GenericComponents", 
    "LOG_DEBUG_DEV", 
    "Math", 
    "RemoveOnDeathComponent", 
    "ReplicableDynamicScriptComponent", 
    "SoundOnDeathComponent", 
    "SpawnOnDeathComponent", 
    "absolute_import", 
    "changeModel", 
    "loadPrefab", 
    "partial", 
    "registerReplicableComponent", 
    "removeGameObject"
  ]
}

### DeathComponent.ChangeModelOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "delay", 
    "domain", 
    "editorTitle", 
    "group", 
    "modelPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DeathComponent.DeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "cgf_components_common.state_components.DeathComponentDescriptor"
  ]
}

### DeathComponent.DeathComponentDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "category", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DeathComponent.DeathComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ChangeModelOnDeathComponentActivated", 
    "ChangeModelOnDeathComponentDeactivated", 
    "EffectOnDeathComponentActivated", 
    "Reactions", 
    "RemoveOnDeathActivated", 
    "SoundOnDeathComponentActivated", 
    "SpawnOnDeathActivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### DeathComponent.DeathComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DeathComponent.DeathComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DeathComponent.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DeathComponent.EffectOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "attachToGO", 
    "delay", 
    "domain", 
    "editorTitle", 
    "effectPath", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DeathComponent.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### DeathComponent.RemoveOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "delay", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DeathComponent.ReplicableDynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

### DeathComponent.SoundOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "attachToGO", 
    "delay", 
    "domain", 
    "editorTitle", 
    "group", 
    "soundPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DeathComponent.SpawnOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "attachToGO", 
    "category", 
    "delay", 
    "domain", 
    "editorTitle", 
    "prefabPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DeathComponent.changeModel

- Kind: function
- Signature: (go, modelPath, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "go", 
      "modelPath", 
      "spaceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DeathComponent.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DeathComponent.loadPrefab

- Kind: function
- Signature: (prefabPath, go, tr, loadIntoHierarchy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "prefabPath", 
      "go", 
      "tr", 
      "loadIntoHierarchy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DeathComponent.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DeathComponent.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DeathComponent.registerReplicableComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DeathComponent.removeGameObject

- Kind: function
- Signature: (go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DeathComponent.py", 
    "first_line": 25, 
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

- DeathComponent.ChangeModelOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- DeathComponent.DeathComponentDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- DeathComponent.DeathComponentSystem — DECLARES_METHOD → DeathComponent.DeathComponentSystem.update (Runtime class dictionary)
- DeathComponent.DeathComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- DeathComponent.DeathComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- DeathComponent.DeathComponent — INHERITS → cgf_components_common.state_components.DeathComponentDescriptor (Runtime class __bases__)
- DeathComponent.EffectOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- DeathComponent.RemoveOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- DeathComponent.ReplicableDynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)
- DeathComponent.SoundOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- DeathComponent.SpawnOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- DeathComponent.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- DeathComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- DeathComponent — IMPORTS → CGF (Runtime module namespace reference)
- DeathComponent — IMPORTS → GenericComponents (Runtime module namespace reference)
- DeathComponent — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:58Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
