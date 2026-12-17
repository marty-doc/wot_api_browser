# last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta runtime API

- Module: last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:30Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "ObeliskMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent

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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent"
}

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent"
}

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent", 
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

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setNameS", 
    "as_setStateS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta.as_setNameS

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/ObeliskMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta.as_setStateS

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/ObeliskMeta.py", 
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

- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta.as_setNameS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta.as_setStateS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:30Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 23 relationships.
