# gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:11Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "StorageCategoryStorageViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent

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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent"
}

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent"
}

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setTabCounterS", 
    "as_setTabsDataS", 
    "onOpenTab", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta.as_setTabCounterS

- Kind: method
- Signature: (self, sectionIdx, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectionIdx", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageCategoryStorageViewMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta.as_setTabsDataS

- Kind: method
- Signature: (self, tabs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageCategoryStorageViewMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta.onOpenTab

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageCategoryStorageViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta.setActiveState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageCategoryStorageViewMeta.py", 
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

- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta.as_setTabCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta.as_setTabsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta.onOpenTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:11Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
