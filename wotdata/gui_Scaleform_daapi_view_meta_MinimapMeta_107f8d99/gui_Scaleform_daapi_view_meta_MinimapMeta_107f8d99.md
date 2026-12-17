# gui.Scaleform.daapi.view.meta.MinimapMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.MinimapMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:54Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.MinimapMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "MinimapMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent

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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent"
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent"
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "applyNewSize", 
    "as_clearScenarioEventS", 
    "as_disableHintPanelS", 
    "as_enableHintPanelWithDataS", 
    "as_initPrebattleSizeS", 
    "as_setAlphaS", 
    "as_setBackgroundS", 
    "as_setScenarioEventS", 
    "as_setScenarioEventVisibleS", 
    "as_setSizeS", 
    "as_setVisibleS", 
    "as_showVehiclesNameS", 
    "as_updateHintPanelDataS", 
    "onMinimapClicked"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.applyNewSize

- Kind: method
- Signature: (self, sizeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sizeIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_clearScenarioEventS

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_disableHintPanelS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_enableHintPanelWithDataS

- Kind: method
- Signature: (self, isStrategicArtyView, isSPG)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isStrategicArtyView", 
      "isSPG"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_initPrebattleSizeS

- Kind: method
- Signature: (self, preferableSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferableSize"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_setAlphaS

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alpha"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_setBackgroundS

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_setScenarioEventS

- Kind: method
- Signature: (self, id, path, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "id", 
      "path", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_setScenarioEventVisibleS

- Kind: method
- Signature: (self, id, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id", 
      "visible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_setSizeS

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_setVisibleS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_showVehiclesNameS

- Kind: method
- Signature: (self, visibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibility"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_updateHintPanelDataS

- Kind: method
- Signature: (self, isStrategicArtyView, isSPG)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isStrategicArtyView", 
      "isSPG"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.onMinimapClicked

- Kind: method
- Signature: (self, x, y, buttonIdx, mapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "buttonIdx", 
      "mapScaleIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapMeta.py", 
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

- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.MinimapMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_clearScenarioEventS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_disableHintPanelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_enableHintPanelWithDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_initPrebattleSizeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_setAlphaS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_setBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_setScenarioEventS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_setScenarioEventVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_setSizeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_setVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_showVehiclesNameS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.as_updateHintPanelDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:54Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 35 relationships.
