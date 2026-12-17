# frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:01Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "FrontlineInGameRankMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent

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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setRankS", 
    "as_triggerLevelUpS", 
    "as_updateProgressS", 
    "levelUpAnimationComplete"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta.as_setRankS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineInGameRankMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta.as_triggerLevelUpS

- Kind: method
- Signature: (self, previousProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "previousProgress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineInGameRankMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta.as_updateProgressS

- Kind: method
- Signature: (self, previousProgress, currentProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "previousProgress", 
      "currentProgress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineInGameRankMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta.levelUpAnimationComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineInGameRankMeta.py", 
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

- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta.as_setRankS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta.as_triggerLevelUpS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta.as_updateProgressS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta.levelUpAnimationComplete (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineInGameRankMeta.FrontlineInGameRankMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:01Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
