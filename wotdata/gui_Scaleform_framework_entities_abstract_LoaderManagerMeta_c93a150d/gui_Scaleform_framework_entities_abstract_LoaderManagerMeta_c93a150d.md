# gui.Scaleform.framework.entities.abstract.LoaderManagerMeta runtime API

- Module: gui.Scaleform.framework.entities.abstract.LoaderManagerMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:10Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "LoaderManagerMeta"
  ]
}

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent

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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_cancelLoadViewS", 
    "as_loadViewS", 
    "viewInitializationError", 
    "viewLoadCanceled", 
    "viewLoadError", 
    "viewLoaded"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta.as_cancelLoadViewS

- Kind: method
- Signature: (self, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/LoaderManagerMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta.as_loadViewS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/LoaderManagerMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta.viewInitializationError

- Kind: method
- Signature: (self, alias, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "viewName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/LoaderManagerMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta.viewLoadCanceled

- Kind: method
- Signature: (self, alias, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "viewName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/LoaderManagerMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta.viewLoadError

- Kind: method
- Signature: (self, alias, viewName, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "viewName", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/LoaderManagerMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta.viewLoaded

- Kind: method
- Signature: (self, alias, viewName, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "viewName", 
      "view"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/LoaderManagerMeta.py", 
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

- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta.as_cancelLoadViewS (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta.as_loadViewS (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta.viewInitializationError (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta.viewLoadCanceled (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta.viewLoadError (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta.viewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:10Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 27 relationships.
