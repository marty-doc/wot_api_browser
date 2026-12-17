# frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:02Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "FrontlineMissionsPanelMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent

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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setMissionDescriptionValueS", 
    "as_setNearestHQS", 
    "as_setPrimaryMissionS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta.as_setMissionDescriptionValueS

- Kind: method
- Signature: (self, descValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineMissionsPanelMeta.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta.as_setNearestHQS

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineMissionsPanelMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta.as_setPrimaryMissionS

- Kind: method
- Signature: (self, messageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineMissionsPanelMeta.py", 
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

- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta.as_setMissionDescriptionValueS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta.as_setNearestHQS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta.as_setPrimaryMissionS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:02Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
