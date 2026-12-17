# frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:00Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "FrontlineDamagePanelMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent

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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.FrontlineDamagePanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_setGeneralBonusS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.FrontlineDamagePanelMeta.as_setGeneralBonusS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.FrontlineDamagePanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineDamagePanelMeta.py", 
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

- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.FrontlineDamagePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.FrontlineDamagePanelMeta.as_setGeneralBonusS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.FrontlineDamagePanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:00Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 22 relationships.
