# last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta runtime API

- Module: last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:32Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "PointCounterMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_BaseDAAPIComponent__destroyPythonComponents", 
    "_BaseDAAPIComponent__fireRegisteringEvent", 
    "_BaseDAAPIComponent__unregisterPythonComponent", 
    "_dispose", 
    "_disposeWithReloading", 
    "_invalidate", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "components", 
    "componentsSnapshot", 
    "getActive", 
    "getAlias", 
    "getComponent", 
    "guiLoader", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "reloadComponents", 
    "setActive", 
    "setAlias", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyReloading"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "event", 
      "componentPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "viewPy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent"
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent"
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_enableAnimationS", 
    "as_setSoulsCapS", 
    "as_updateCountS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta.as_enableAnimationS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/PointCounterMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta.as_setSoulsCapS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/PointCounterMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta.as_updateCountS

- Kind: method
- Signature: (self, count, reasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "count", 
      "reasonType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/PointCounterMeta.py", 
    "first_line": 11, 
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

- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta.as_enableAnimationS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta.as_setSoulsCapS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta.as_updateCountS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:32Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
