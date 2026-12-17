# gui.Scaleform.daapi.view.meta.SlotsPanelMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.SlotsPanelMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:02Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "SlotsPanelMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent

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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent"
}

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent"
}

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setPanelPropsS", 
    "as_setSlotsS", 
    "as_updateSlotS", 
    "getSlotTooltipBody"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta.as_setPanelPropsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SlotsPanelMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta.as_setSlotsS

- Kind: method
- Signature: (self, orders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orders"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SlotsPanelMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta.as_updateSlotS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SlotsPanelMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta.getSlotTooltipBody

- Kind: method
- Signature: (self, orderID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SlotsPanelMeta.py", 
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

- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta.as_setPanelPropsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta.as_setSlotsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta.as_updateSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta.getSlotTooltipBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SlotsPanelMeta.SlotsPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:02Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
